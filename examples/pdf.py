"""Set KGX3_API_KEY and supply an openly accessible PDF."""
import argparse
import json
from kgx3 import KGX3Client

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("title")
    p.add_argument("pdf_url")
    args = p.parse_args()
    with KGX3Client() as client:
        print(json.dumps(client.submit_pdf(args.title, args.pdf_url), indent=2))
