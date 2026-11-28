"""Small synchronous client; never retries a POST automatically."""
import os
from urllib.parse import urlsplit
import requests

ENDPOINT = "https://preprintwatch.com/wp-json/pw-kgx3/v1/submit"
STAGES = ("Normal Science", "Model Drift", "Model Crisis",
          "Model Revolution", "Paradigm Change")


class KGX3Error(RuntimeError):
    """An HTTP, transport or response-contract failure."""


def normalize_stage(value):
    """Map the historical fifth-stage alias; unknown labels remain unknown."""
    if not isinstance(value, str):
        return None
    labels = {stage.casefold(): stage for stage in STAGES}
    labels["paradigm shift"] = STAGES[-1]
    return labels.get(value.strip().casefold())


def analysis_fields(response):
    """Extract benchmark fields without discarding the original response."""
    if not isinstance(response, dict) or response.get("success") is not True:
        raise KGX3Error("API did not report success")
    analysis = response.get("kgx3_analysis")
    if not isinstance(analysis, dict):
        raise KGX3Error("Missing kgx3_analysis object")
    raw = analysis.get("stage_display")
    stage = normalize_stage(raw)
    if stage is None:
        raise KGX3Error("Missing or unrecognised stage_display")
    return {"stage": stage, "stage_raw": raw,
            "paradigm_framing": analysis.get("paradigm_framing"),
            "highlights": analysis.get("highlights")}


def _required_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be non-empty text")
    return value.strip()


class KGX3Client:
    def __init__(self, api_key=None, *, timeout=180, session=None):
        self._key = _required_text(
            api_key if api_key is not None else os.getenv("KGX3_API_KEY"), "API key")
        if timeout <= 0:
            raise ValueError("timeout must be positive")
        self.timeout = timeout
        self.session = session if session is not None else requests.Session()
        self._owns_session = session is None

    def close(self):
        if self._owns_session:
            self.session.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _submit(self, payload):
        try:
            response = self.session.post(
                ENDPOINT, json=payload, timeout=self.timeout,
                headers={"X-API-Key": self._key, "Content-Type": "application/json"},
                allow_redirects=False)
        except requests.RequestException:
            raise KGX3Error("Transport failure; submission outcome may be unknown") from None
        if not 200 <= response.status_code < 300:
            raise KGX3Error(f"HTTP {response.status_code}; no automatic resubmission")
        try:
            data = response.json()
        except ValueError:
            raise KGX3Error("Non-JSON response") from None
        if not isinstance(data, dict) or data.get("success") is not True:
            raise KGX3Error("API did not report success")
        return data

    def submit_pdf(self, title, pdf_url, email=None):
        title = _required_text(title, "title")
        pdf_url = _required_text(pdf_url, "pdf_url")
        url = urlsplit(pdf_url)
        if (url.scheme != "https" or not url.hostname or url.username is not None
                or url.password is not None or not url.path.lower().endswith(".pdf")):
            raise ValueError("pdf_url must be a public HTTPS URL with a .pdf path")
        payload = {"title": title, "pdf_url": pdf_url}
        if email is not None and email.strip():
            payload["email"] = email.strip()
        return self._submit(payload)

    def submit_metadata(self, title, abstract, *, doi=None):
        """Requires a META0-enabled key. The placeholder is not a PDF download."""
        title = _required_text(title, "title")
        abstract = _required_text(abstract, "abstract")
        doi = (doi or "").strip()
        for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
            if doi.lower().startswith(prefix):
                doi = doi[len(prefix):]
                break
        from urllib.parse import quote
        placeholder = "https://doi.org/" + quote(doi or "no-doi", safe="/") + ".pdf"
        data = self._submit({"title": title, "abstract": abstract,
                             "pdf_url": placeholder})
        analysis_fields(data)
        return data
