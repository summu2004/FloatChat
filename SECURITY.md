# Security policy

FloatChat is under development; no production release is currently supported.

## Reporting vulnerabilities

Use the repository's Security tab and private vulnerability reporting if enabled. If unavailable, contact the maintainer privately through a contact channel they publish. Do not post exploit details, credentials or private server information in public issues. Include the affected commit, impact, and minimal safe reproduction steps. No response-time guarantee is made.

## Deployment precautions

- Keep `.env`, API keys, database passwords, SSH credentials and private endpoints out of Git, logs and client bundles.
- Rotate any exposed credential immediately; deleting a file from the latest commit does not remove it from history.
- Use least-privilege service accounts, authenticated HTTPS, network restrictions and read-only analytical access where appropriate.
- Do not expose Qwen, PostgreSQL or unauthenticated development services to the internet.
- Treat model-generated queries and retrieved documents as untrusted; validate inputs and enforce resource limits.
- Review dependency updates, container images and backups before production use.

Do not test against systems or datasets without authorization.
