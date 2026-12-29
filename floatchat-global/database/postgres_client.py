"""Application metadata database, separate from ocean measurements."""
import os
from pathlib import Path
from contextlib import contextmanager
import psycopg

@contextmanager
def connect():
    with psycopg.connect(os.environ['DATABASE_URL']) as conn:
        yield conn

def migrate():
    with connect() as conn:
        conn.execute('SELECT pg_advisory_xact_lock(728403)')
        conn.execute('CREATE TABLE IF NOT EXISTS schema_migrations (name text PRIMARY KEY, applied_at timestamptz DEFAULT now())')
        for path in sorted(Path(__file__).with_name('migrations').glob('*.sql')):
            if not conn.execute('SELECT 1 FROM schema_migrations WHERE name=%s', (path.name,)).fetchone():
                conn.execute(path.read_text())
                conn.execute('INSERT INTO schema_migrations(name) VALUES (%s)', (path.name,))

if __name__ == '__main__':
    migrate()
