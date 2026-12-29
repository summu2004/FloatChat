"""Read-only analytical access to a snapshot of published files."""
from contextlib import contextmanager
from pathlib import Path
import os
import duckdb
from .catalog import active_files

@contextmanager
def connect(root=None):
    files = active_files(root)
    if not files['profiles']:
        raise RuntimeError('No published profiles; run processing.pipeline first')
    con = duckdb.connect(':memory:')
    try:
        con.execute('SET threads = ?', [int(os.getenv('DUCKDB_THREADS', '4'))])
        con.execute('SET memory_limit = ?', [os.getenv('DUCKDB_MEMORY_LIMIT', '4GB')])
        for name, paths in files.items():
            con.read_parquet(paths, union_by_name=True).create_view(name + '_raw')
        con.execute(Path(__file__).with_name('schema.sql').read_text())
        yield con
    finally:
        con.close()
