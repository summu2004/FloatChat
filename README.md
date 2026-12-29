# FloatChat Global

AI-powered global Argo ocean data discovery, scientific analysis and visualization.

[![FloatChat CI](https://github.com/summu2004/FloatChat/actions/workflows/ci.yml/badge.svg)](https://github.com/summu2004/FloatChat/actions/workflows/ci.yml)

**Status: development assembly — not a validated production release.** Inspired by Smart India Hackathon 2025 problem statement SIH25040 (FloatChat, Ministry of Earth Sciences). This repository is an independent implementation, not an official Argo or ministry service.

## Objectives

- Discover global Argo profiles from the earliest available observations through the latest synchronized data.
- Query temperature, salinity, pressure and available biogeochemical measurements through natural language and structured filters.
- Preserve scientific quality flags and measurement provenance; support profiles, maps, time series and exports.
- Maintain a self-hosted, incrementally updated dataset without requiring paid cloud services.

These are project goals; coverage, correctness and performance have not yet been established.

## Architecture

```mermaid
flowchart TD
    A[Argo GDAC] --> B[Ingestion / rsync]
    B --> C[Raw NetCDF]
    C --> D[Processing / QC]
    D --> E[Parquet generations]
    E --> F[DuckDB catalog and queries]
    F --> G[FastAPI]
    H[Private Qwen API] <--> I[AI query planning]
    J[Scientific knowledge] --> I
    I <--> G
    G <--> K[React / Plotly / MapLibre]
    L[PostgreSQL provisioned] -. planned persistence .-> G
```

## Technology stack

| Layer | Technology |
|---|---|
| Ingestion | Python, rsync, SQLite state |
| Processing | Xarray, NetCDF4, PyArrow, GSW |
| Analytics | Parquet, DuckDB, NumPy, pandas |
| Application storage | PostgreSQL (provisioned; session persistence pending) |
| AI | Private OpenAI-compatible Qwen API, lexical knowledge retrieval |
| API | FastAPI, Pydantic |
| Frontend | React, TypeScript, Vite, Plotly, MapLibre |
| Deployment | Docker Compose, Nginx, systemd |

## Repository layout

```text
FloatChat/
├── .github/workflows/ci.yml
├── floatchat-global/
│   ├── ai/          # Query planning and responses
│   ├── backend/     # API and services
│   ├── config/      # Reference configuration
│   ├── database/    # Catalog and queries
│   ├── deployment/  # Container and timer configuration
│   ├── docs/        # Technical documentation
│   ├── frontend/    # Web application
│   ├── ingestion/   # Synchronization
│   ├── knowledge/   # Scientific reference notes
│   ├── processing/  # NetCDF to Parquet
│   ├── scientific/  # Oceanographic calculations
│   ├── scripts/     # Operations
│   └── tests/       # Synthetic tests
├── README.md
├── LICENSE
├── SECURITY.md
└── CONTRIBUTING.md
```

`floatchat-data/` is local storage, excluded from Git. Keep it on the server SSD outside the application build context.

## Development and deployment

Requirements: Git, Python 3.11+, Node.js 22, and Linux for rsync/systemd ingestion. Docker Compose is used for container deployment. On Windows use WSL2 or a Linux server for ingestion.

```bash
git clone https://github.com/summu2004/FloatChat.git
cd FloatChat/floatchat-global
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest tests -ra
cd frontend
npm install
npm run build
```

On Windows activate the virtual environment with `.venv\Scripts\Activate.ps1` instead of `source`.

For deployment, follow the [application README](floatchat-global/README.md). Copy `.env.example` to `.env`, configure the absolute data root, private Qwen endpoint and credentials locally, and set storage permissions. Do not commit real secrets. Host Python execution requires explicitly exported environment variables. Validate the application against a small sample before running any global mirror. Use only one scheduled writer.

## Documentation

[Architecture](floatchat-global/docs/architecture.md) · [Data dictionary](floatchat-global/docs/data_dictionary.md) · [API reference](floatchat-global/docs/api_reference.md) · [User guide](floatchat-global/docs/user_guide.md)

## Validation and limitations

CI runs Python tests and the frontend build; it does not validate live Qwen, PostgreSQL, global ingestion, or scientific correctness. Global deduplication, compaction, generation cleanup, persistent sessions, centralized YAML loading, reproducible dependency locks and production security remain pending. No basemap is supplied by default. Never expose the private model endpoint publicly.

## Data and acknowledgements

Argo observations are provided by the international Argo program and participating national programs. See [Argo](https://argo.ucsd.edu/) and [Argo data access](https://argo.ucsd.edu/data/). Cite the data used in scientific work, including the Argo dataset DOI [10.17882/42182](https://doi.org/10.17882/42182), and follow the applicable data attribution requirements. Third-party data and dependencies retain their own terms.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Source licensing is described in [LICENSE](LICENSE).
