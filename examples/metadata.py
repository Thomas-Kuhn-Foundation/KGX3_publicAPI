"""Set KGX3_API_KEY to a META0-enabled key."""
import argparse
import json
from kgx3 import KGX3Client, analysis_fields

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("title")
    p.add_argument("abstract")
    p.add_argument("--doi")
    args = p.parse_args()
    with KGX3Client() as client:
        result = client.submit_metadata(args.title, args.abstract, doi=args.doi)
        print(json.dumps(analysis_fields(result), indent=2))
