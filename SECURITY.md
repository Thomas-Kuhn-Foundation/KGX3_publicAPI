# Security and responsible API use

Never put API credentials in source files, notebook cells, browser JavaScript, command-line arguments, logs or shared outputs. Use a local environment variable or Google Colab Secrets. Treat credentials previously committed to this public repository as exposed: rotate or revoke them at their issuing service. Removing them from current notebook cells does not remove them from old commits, forks or caches. History rewriting is a separate maintainer decision.

Only submit documents and metadata you have permission to send to the remote service. Do not submit confidential manuscripts, personal information or restricted content without appropriate authorisation. The optional email field is sent to the service; omit it unless necessary.

The client does not automatically retry POST requests because idempotency and billing behaviour are not documented. A timeout can mean the request was processed remotely. Follow the service operator's usage limits.

Report security issues privately using an established contact channel with the [Thomas Kuhn Foundation](https://thomaskuhnfoundation.org). Do not include credentials, private manuscripts or exploitable details in public issues.
