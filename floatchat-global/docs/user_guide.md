# FloatChat Global — User guide

## Start the application
Extract all module archives into one project root and use the previously supplied expanded ingestion and processing source files. Install the Python dependencies for ingestion, processing, database, AI and API, plus rsync on Linux. Configure environment variables before starting services:
```bash
export ARGO_DATA_ROOT=/path/to/ssd/floatchat-data
export QWEN_BASE_URL=http://your-private-api/v1
export QWEN_MODEL=your-model-name
# Set QWEN_API_KEY and FLOATCHAT_API_KEY securely if required.
python -m ingestion.sync --dry-run
python -m ingestion.sync
python -m processing.pipeline --workers 4
uvicorn backend.main:app --host 127.0.0.1 --port 8000
```
In another terminal:
```bash
cd frontend
npm install
npm run dev
```
Open the URL printed by Vite (normally localhost:5173). Use Settings to supply the API key if enabled. Configure the frontend API proxy/base URL and basemap as needed. Do not expose the development server publicly. Run `python -m scripts.incremental_update` for incremental ingestion/processing or configure the provided systemd timer.

## Explore data
Use Chat for natural-language questions, Ocean Explorer for geographic/date/pressure filters, Dashboard for bounded summaries, Float Details for available profile observations and Data Download for CSV. Example questions:
- Show temperature profiles in the Indian Ocean during 2020.
- Compare returned salinity observations in two specified regions and dates.
- Show dissolved oxygen observations between 100 and 500 dbar.

Select a parameter, region and time range; narrow the query if the limit is reached. Pressure is in dbar, not meters. Maps represent available observations, not continuous coverage. A plotted trajectory based on profile positions is not the full measured trajectory. Exact float-ID filtering and paired temperature–salinity integration are incomplete.

## Interpret results
Check QC, units, dates, data freshness and truncation. A mean of returned rows is not an ocean-wide or area-weighted mean. Missing values are not zeros. Do not treat AI explanations as independently verified scientific results. Use source_file and profile indices to trace observations back to NetCDF.

## Troubleshooting
- No observations: check dates, region, parameter availability, QC and whether processing has published active generations.
- API error: check `/api/v1/health`, API key, CORS/proxy settings and backend logs.
- Chat error: verify private Qwen endpoint, model and JSON-response compatibility.
- Stale data: inspect `state/sync_status.json` and ingestion logs; a successful sync does not imply processing has completed.
- Slow queries: reduce scope and limit; benchmark before tuning workers or database resources.

## Current limitations
This is a development build. Full live integration, global deduplication, compaction, persistent authentication and sessions, scientific validation and browser testing remain pending. YAML files are reference configuration until centralized loading is integrated. Use the official Argo documentation at https://argo.ucsd.edu/ and TEOS-10 at https://www.teos-10.org/ for scientific reference.
