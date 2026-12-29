Run from the project root using `python -m scripts.<name>`.

- initial_download --dry-run previews acquisition; omit flag to download.
- process_historical_data --workers 4 --limit 100 runs a bounded trial.
- incremental_update --workers 4 runs one sequential update; schedule externally, without a competing ingestion scheduler.
- rebuild_catalog writes a diagnostic inventory; the existing database reads active pointers directly, so this does not compact or change its catalog.
- validate_dataset --full decodes batches; default checks schemas and metadata only. Neither verifies scientific accuracy.
- benchmark --parameter TEMP --runs 3 measures bounded query latency, not global throughput.
- backup /external/new-backup --dry-run previews; stop all writers and PostgreSQL before using --confirm-stopped. Use a separate storage device. External PostgreSQL volumes and project configuration require separate backups. Failed backups may leave partial destinations.

Requires earlier ingestion, processing and database modules and their dependencies, plus rsync. Integration tests require real data and are pending.
