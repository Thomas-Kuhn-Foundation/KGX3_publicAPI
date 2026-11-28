"""Command-line access. Set KGX3_API_KEY outside the command line."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
import time

from .client import KGX3Client, KGX3Error, analysis_fields


def batch(client, input_path, output_path, pause=0.35):
    """Append one JSON line per row; resume only with the same input bytes."""
    source = Path(input_path)
    target = Path(output_path)
    if source.resolve() == target.resolve():
        raise ValueError("Input and output must be different files")
    if pause < 0:
        raise ValueError("pause must be non-negative")
    fingerprint = hashlib.sha256(source.read_bytes()).hexdigest()
    done = set()
    if target.exists():
        with target.open(encoding="utf-8") as prior:
            for line in prior:
                if not line.strip():
                    continue
                item = json.loads(line)
                if item.get("input_sha256") != fingerprint:
                    raise ValueError("Checkpoint belongs to a different input file")
                done.add(item["row"])
    with source.open(newline="", encoding="utf-8-sig") as infile:
        reader = csv.DictReader(infile)
        if not {"title", "abstract"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires title and abstract columns (optional doi)")
        with target.open("a", encoding="utf-8") as out:
            for index, row in enumerate(reader, 1):
                if index in done:
                    continue
                record = {"input_sha256": fingerprint, "row": index,
                          "doi": row.get("doi"), "title": row.get("title")}
                try:
                    data = client.submit_metadata(row.get("title"), row.get("abstract"),
                                                  doi=row.get("doi"))
                    record.update(analysis_fields(data))
                    record.update(status="success", response=data)
                except (ValueError, KGX3Error) as exc:
                    record.update(status="error", error=str(exc))
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
                out.flush()
                time.sleep(pause)


def main(argv=None):
    parser = argparse.ArgumentParser(description="KGX3 public API client")
    parser.add_argument("--timeout", type=float, default=180)
    commands = parser.add_subparsers(dest="mode", required=True)
    pdf = commands.add_parser("pdf")
    pdf.add_argument("--title", required=True)
    pdf.add_argument("--url", required=True)
    pdf.add_argument("--email")
    meta = commands.add_parser("metadata")
    meta.add_argument("--title", required=True)
    meta.add_argument("--abstract", required=True)
    meta.add_argument("--doi")
    bulk = commands.add_parser("batch")
    bulk.add_argument("input_csv")
    bulk.add_argument("output_jsonl")
    bulk.add_argument("--pause", type=float, default=0.35)
    args = parser.parse_args(argv)
    try:
        with KGX3Client(timeout=args.timeout) as client:
            if args.mode == "batch":
                batch(client, args.input_csv, args.output_jsonl, args.pause)
                return 0
            if args.mode == "pdf":
                result = client.submit_pdf(args.title, args.url, args.email)
            else:
                result = client.submit_metadata(args.title, args.abstract, doi=args.doi)
            print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, KGX3Error, OSError) as exc:
        print(f"KGX3: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
