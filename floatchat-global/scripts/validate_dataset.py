"""Check published Parquet schemas and optionally decode every row group."""
import argparse
import json
import pyarrow.parquet as pq
from database.catalog import active_files
from processing.parquet_writer import PROFILE_SCHEMA, MEASUREMENT_SCHEMA

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true')
    args = parser.parse_args()
    files = active_files()
    counts = {}
    failures = 0
    for name, paths in files.items():
        expected = PROFILE_SCHEMA if name == 'profiles' else MEASUREMENT_SCHEMA
        counts[name] = 0
        for path in paths:
            try:
                with pq.ParquetFile(path) as f:
                    if not f.schema_arrow.equals(expected, check_metadata=False):
                        raise ValueError('schema mismatch')
                    if args.full:
                        for batch in f.iter_batches(batch_size=65536):
                            batch.validate(full=True)
                    counts[name] += f.metadata.num_rows
            except Exception as exc:
                failures += 1
                print(f'{path}: {exc}')
    print(json.dumps({'rows': counts, 'failures': failures}))
    return int(bool(failures or not files['profiles']))

if __name__ == '__main__':
    raise SystemExit(main())
