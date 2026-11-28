import csv
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock
import requests
from kgx3 import KGX3Client, KGX3Error, analysis_fields, normalize_stage
from kgx3.__main__ import batch


def response(data, status=200):
    r = Mock(status_code=status)
    r.json.return_value = data
    return r


def successful(stage="Normal Science"):
    return {"success": True, "kgx3_analysis": {"stage_display": stage,
            "paradigm_framing": "Example", "highlights": ["Example"]}}


class ClientTests(unittest.TestCase):
    def setUp(self):
        self.session = Mock()
        self.session.post.return_value = response(successful())
        self.client = KGX3Client("test-only", session=self.session)

    def test_pdf_payload(self):
        self.client.submit_pdf("Study", "https://example.org/paper.pdf", "a@example.org")
        kw = self.session.post.call_args.kwargs
        self.assertEqual(kw["json"]["email"], "a@example.org")
        self.assertEqual(kw["headers"]["X-API-Key"], "test-only")
        self.assertFalse(kw["allow_redirects"])

    def test_metadata_payload(self):
        self.client.submit_metadata("Study", "Abstract", doi="https://doi.org/10.1/test")
        self.assertEqual(self.session.post.call_args.kwargs["json"],
                         {"title": "Study", "abstract": "Abstract",
                          "pdf_url": "https://doi.org/10.1/test.pdf"})

    def test_alias_and_unknown(self):
        self.assertEqual(normalize_stage("Paradigm Shift"), "Paradigm Change")
        self.assertIsNone(normalize_stage("Unknown"))
        self.assertEqual(analysis_fields(successful("Paradigm Shift"))["stage_raw"],
                         "Paradigm Shift")

    def test_invalid_input(self):
        for url in ("http://example.org/a.pdf", "https://example.org/a", "file:///a.pdf"):
            with self.assertRaises(ValueError):
                self.client.submit_pdf("Study", url)
        with self.assertRaises(ValueError):
            self.client.submit_metadata("Study", "")
        self.session.post.assert_not_called()

    def test_http_and_redirect(self):
        for status in (302, 401, 429, 500):
            self.session.post.return_value = response({}, status)
            with self.assertRaisesRegex(KGX3Error, f"HTTP {status}"):
                self.client.submit_metadata("Study", "Abstract")
        self.assertEqual(self.session.post.call_count, 4)

    def test_timeout_no_retry(self):
        self.session.post.side_effect = requests.Timeout("secret")
        with self.assertRaisesRegex(KGX3Error, "outcome may be unknown"):
            self.client.submit_metadata("Study", "Abstract")
        self.session.post.assert_called_once()

    def test_non_json(self):
        self.session.post.return_value.json.side_effect = ValueError()
        with self.assertRaisesRegex(KGX3Error, "Non-JSON"):
            self.client.submit_metadata("Study", "Abstract")

    def test_invalid_response(self):
        for data in ({}, {"success": True}, successful("Unknown")):
            self.session.post.return_value = response(data)
            with self.assertRaises(KGX3Error):
                self.client.submit_metadata("Study", "Abstract")

    def test_batch_resume(self):
        with tempfile.TemporaryDirectory() as directory:
            inp = Path(directory) / "input.csv"
            out = Path(directory) / "output.jsonl"
            inp.write_text("title,abstract\nStudy,Abstract\nMissing,\n", encoding="utf-8")
            batch(self.client, inp, out, 0)
            batch(self.client, inp, out, 0)
            rows = [json.loads(line) for line in out.read_text().splitlines()]
            self.assertEqual([row["status"] for row in rows], ["success", "error"])
            self.session.post.assert_called_once()
            inp.write_text("title,abstract\nOther,Abstract\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "different input"):
                batch(self.client, inp, out, 0)


if __name__ == "__main__":
    unittest.main()
