# FloatChat Global

Global Argo discovery, scientific analysis and conversational interface. Assemble all previously supplied modules in this directory, including the expanded ingestion and processing code.

## Run

1. Copy `.env.example` to `.env`. Set the absolute SSD path, Qwen endpoint/model, private API key and a strong URL-safe PostgreSQL password. Keep `.env` private. The Qwen endpoint must be reachable from the container.
2. Create the SSD directory and grant container UID/GID 10001 access. Keep raw data outside the build context. The included `.dockerignore` excludes secrets and common local build artifacts; extend it for any additional sensitive files because the backend Dockerfile copies the build context.
3. Run `make up`, `make migrate`, then `make preview` and `make update`. Open http://localhost:8080 and enter the API key in Settings. The initial mirror can take substantial time and storage.
4. For recurring updates use the supplied systemd timer (configure its host environment and paths separately) or schedule `make update`, not both. Avoid concurrent host/container writers and use matching storage permissions.

## Development

`make install` and `make test` run locally with Python 3.11+. For host execution export environment variables explicitly; Python modules do not automatically load `.env`. The YAML files are reference configuration until centralized loading is implemented.

## Limitations

This is a development assembly, not a validated production release. Global deduplication, compaction, old generation cleanup, real-data scientific validation and end-to-end integration remain pending. PostgreSQL is provisioned but current session storage is in memory. Dependency ranges are not a reproducible lockfile. The default HTTP listener is loopback-only; configure authenticated HTTPS before external exposure. No basemap is supplied by default. Do not expose the private Qwen endpoint publicly.
