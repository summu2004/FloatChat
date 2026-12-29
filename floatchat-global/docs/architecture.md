# FloatChat Global — Architecture

## Scope
Global historical and newly published Argo observations, including Core, BGC and deep observations. Coverage depends on the GDAC archive; this is not continuous global ocean sampling.

## Data flow
```mermaid
flowchart TD
 A[Argo GDAC] --> B[rsync ingestion]
 B --> C[Raw NetCDF and SQLite manifest]
 C --> D[Processing workers and QC]
 D --> E[Parquet generations]
 E --> F[Active catalog and DuckDB views]
 F --> G[Validated query tools]
 G --> H[FastAPI]
 I[Private Qwen API] <--> J[AI orchestrator]
 J <--> G
 J --> H
 H <--> K[React frontend]
 L[PostgreSQL application storage] -. planned persistence .-> H
```

## Components and boundaries
- Ingestion: rsync with retries, partial transfer recovery and a Linux file lock; SQLite tracks size, modification time and processing status. Remote deletions are not propagated.
- Processing: xarray/netCDF4 decode profiles; NumPy/pandas apply QC and normalization; GSW converts pressure to depth; PyArrow writes Zstandard Parquet. Raw files remain authoritative.
- Publication: `processed/sources/<prefix>/<hash>/current.json` identifies the active generation. Each generation contains profiles, core and bgc Parquet files. Readers must not glob all generations.
- Database: DuckDB reads active files and applies preliminary source precedence. PostgreSQL is intended for durable application metadata; current chat sessions are in memory.
- AI: Qwen plans structured queries, not arbitrary executable SQL. Parameterized query tools enforce bounds. Scientific knowledge retrieval is lexical and optional in the current orchestrator.
- API/UI: FastAPI exposes bounded data and chat endpoints; React/Vite uses MapLibre and Plotly. API keys are optional in current code; enable protection before exposing service.

## Operations
Set `ARGO_DATA_ROOT` to the SSD directory shared by ingestion, processing and API. Run initial sync, then processing, then scheduled incremental updates. The timer checks every 15 minutes; source publication is asynchronous. Do not run both scheduler and systemd timer unnecessarily. Keep raw, processed, state and logs outside the repository.

## Production gaps
Global source deduplication needs scientific validation, especially synthetic/BGC and multiple sampling schemes. Profile IDs alone are not unique across sampling schemes. Small-file compaction, generation garbage collection, coordinated writer/reader snapshots, deletion reconciliation, persistent sessions, authentication, HTTPS, backups and global-scale benchmarks remain required. The H200 is not required for ingestion or SQL; inference uses the private Qwen API. No throughput or completeness guarantees have been measured.
