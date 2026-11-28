# Contributing

Use GitHub issues to report reproducible client or documentation problems; never include API keys, private papers or personal information. For security issues follow [SECURITY.md](SECURITY.md).

For code changes, create a branch, make a focused change, and run the local offline suite:

```sh
python -m pip install -e .
python -m unittest discover -s tests -v
```

The tests mock the HTTP endpoint; no service key or network access is required. No GitHub Actions workflow is provided. If a change requires real API verification, use an authorised test key, document the mode and service version if available, and avoid publishing private responses.

Do not change historical benchmark outputs or scientific interpretations without documenting the reason, original data and reproducible method. Preserve raw stage labels and keep the public API contract distinct from the proprietary inference engine and the separate CoreSignal route.

The repository currently has no explicit software licence. Public visibility alone is not an open-source licence. No new licence is imposed by this contribution guide; obtain permission from the Foundation for reuse beyond applicable rights.
