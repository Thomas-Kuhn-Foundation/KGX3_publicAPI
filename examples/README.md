# Public API coding examples

Install the Python client from the repository root:

```sh
python -m pip install -e .
```

Set KGX3_API_KEY securely in your shell environment (or use a secret manager); use the key appropriate for the requested mode. The examples do not include any working credentials.

## Python

```sh
python examples/pdf.py "Paper title" "https://example.org/paper.pdf"
python examples/metadata.py "Paper title" "Paper abstract" --doi "10.1234/example"
```

The URL and DOI above are placeholders. Substitute your actual authorised document or metadata.

## Command-line and batch

```sh
python -m kgx3 pdf --title "Paper title" --url "https://example.org/paper.pdf"
python -m kgx3 metadata --title "Paper title" --abstract "Paper abstract"
python -m kgx3 batch examples/input.csv results.jsonl
```

Batch input has lower-case title and abstract columns and an optional doi column. The supplied CSV is a synthetic format example, not benchmark data. Batch output is JSON Lines: one record per attempted row, with input SHA-256, row number, status and either parsed fields plus the complete response or an error. Re-running the same command resumes unattempted rows; attempted errors are not retried automatically. Inspect failures before deliberately submitting them in a new batch. Use a new output path for a different input or service configuration. Do not share an output file containing confidential data, and do not run concurrent writers against it. If a crash leaves an incomplete final line, inspect and repair the checkpoint before resuming; the remote submission may already have completed.

## cURL (META0 mode)

```sh
curl --request POST \
  --url 'https://preprintwatch.com/wp-json/pw-kgx3/v1/submit' \
  --header "X-API-Key: ${KGX3_API_KEY}" \
  --header 'Content-Type: application/json' \
  --max-time 180 --fail-with-body \
  --data '{"title":"Paper title","abstract":"Paper abstract","pdf_url":"https://doi.org/no-doi.pdf"}'
```

On shared machines prefer a secure client or secret manager instead of exposing a credential in the cURL process arguments. Do not enable shell tracing.

## JavaScript (Node.js 18+)

```sh
node examples/metadata.mjs "Paper title" "Paper abstract"
```

Run this server-side, never embed the key in a web page. See [API reference](../docs/API.md) and [security guidance](../SECURITY.md).
