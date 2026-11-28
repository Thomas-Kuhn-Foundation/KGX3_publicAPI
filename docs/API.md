# KGX3 public API reference

This is a client-side reference reconstructed from the Foundation's four notebooks. It describes the observed notebook contract, not an independently verified server specification. API availability, key issuance, quotas, pricing, storage policies and server-side implementation are not established by this repository. Contact the [Thomas Kuhn Foundation](https://thomaskuhnfoundation.org) or [PreprintWatch](https://preprintwatch.com) for the applicable terms and credentials.

## Transport and authentication

- Method: POST
- URL: `https://preprintwatch.com/wp-json/pw-kgx3/v1/submit`
- Headers: `X-API-Key: YOUR_KEY` and `Content-Type: application/json`
- Body: JSON. Do not expose the key in client-side browser code.
- The client deliberately disables redirects and automatic POST retries.

## PDF submission

Use a key authorised for PDF analysis and an openly accessible HTTPS PDF URL. The client requires a path ending in .pdf (query parameters are permitted). The title is required. The original demo optionally sends an email address. A valid URL does not guarantee that the server can fetch the document.

```json
{
  "title": "Title of an accessible research paper",
  "pdf_url": "https://example.org/paper.pdf"
}
```

The example URL is illustrative, not a real paper. Replace it before submitting. To include email, add an `email` string. The PDF demo displays the response without extracting benchmark fields; the precise PDF response schema should be confirmed against an authorised live request.

## META0 metadata submission

Use a META0-enabled key supplied by the service operator. Only title and abstract are substantive inputs. The benchmark notebooks send a placeholder PDF URL because the route validator historically requires that field and the META0 server path is reported to ignore it. This is a mode-specific compatibility convention, not an instruction to fetch a fabricated PDF.

```json
{
  "title": "Illustrative study title",
  "abstract": "Illustrative abstract (not an actual study).",
  "pdf_url": "https://doi.org/no-doi.pdf"
}
```

When a DOI is available the Python client constructs the placeholder from it. The DOI is not sent as a separate request field in the benchmark contract. Do not send such placeholders with PDF-mode keys.

## Response

The META0 notebooks check the top-level `success` flag and extract the following nested fields. This synthetic response illustrates the structure, not an actual inference:

```json
{
  "success": true,
  "kgx3_analysis": {
    "stage_display": "Normal Science",
    "paradigm_framing": "Illustrative framing only.",
    "highlights": ["Illustrative highlight."]
  }
}
```

| Field | Meaning |
| --- | --- |
| success | Boolean success indicator expected by the benchmark client |
| kgx3_analysis.stage_display | Raw stage label |
| kgx3_analysis.paradigm_framing | Service-generated contextual explanation |
| kgx3_analysis.highlights | Supporting highlights; retain the raw returned value |

The client preserves the entire decoded response. `analysis_fields()` extracts these fields, retains the raw stage and normalises the historical alias Paradigm Shift to Paradigm Change. It raises an error for an unknown label rather than guessing. The notebooks do not establish a confidence field in this API contract; the client does not manufacture confidence percentages.

## Failure handling

| Condition | Client behaviour |
| --- | --- |
| Missing key, title or abstract; invalid PDF URL | Reject locally |
| Network failure or timeout | Raise KGX3Error; remote outcome may be unknown |
| Redirect or non-2xx HTTP status | Raise KGX3Error with status; do not follow redirects |
| Non-JSON response | Raise KGX3Error |
| Missing or false success | Raise KGX3Error |
| Missing metadata analysis or unknown stage | Raise KGX3Error in META0 mode |

Common status meanings (401/403 authorisation, 429 throttling, 5xx server failure) are generic HTTP interpretations, not a verified list of KGX3 error codes. Inspect your own service response through authorised channels. Do not blindly resubmit a timed-out request; confirm billing and idempotency semantics with the operator.

## Separate CoreSignal pathway

The historical CoreSignal notebook sends a natural-language prompt, an `apiKey`, `appName: iKuhn` and empty `fileUrl` to `https://pmfm.ai/getbackResponse`, then parses the returned message. It uses a distinct credential (`IKUHN_API_KEY`). Its inferred confidence is self-reported text, not a calibrated probability. This pathway is not included in the KGX3 client because equivalence and public access have not been demonstrated.
