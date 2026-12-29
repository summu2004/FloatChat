
import os
import sqlite3
from pathlib import Path

from ingestion.config import config


class ChangeDetector:

    def __init__(self):
        config.initialize()
        self.initialize_database()

    def connect(self):
        return sqlite3.connect(
            config.manifest_file,
            timeout=60,
        )

    def initialize_database(self):

        with self.connect() as conn:

            conn.execute("PRAGMA journal_mode=WAL")

            conn.execute("""
                CREATE TABLE IF NOT EXISTS files (
                    path TEXT PRIMARY KEY,
                    size INTEGER NOT NULL,
                    modified_ns INTEGER NOT NULL,
                    seen INTEGER NOT NULL DEFAULT 1,
                    status TEXT NOT NULL
                )
            """)

            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_status
                ON files(status)
            """)

    def scan_files(self):

        for root, directories, files in os.walk(
            config.raw_dir
        ):

            directories[:] = [
                directory
                for directory in directories
                if not directory.startswith(".")
            ]

            for filename in files:

                if not filename.endswith(".nc"):
                    continue

                path = Path(root) / filename

                if path.is_symlink():
                    continue

                stat = path.stat()

                yield (
                    path.relative_to(
                        config.raw_dir
                    ).as_posix(),
                    stat.st_size,
                    stat.st_mtime_ns,
                )

    def detect_changes(self) -> dict:

        statement = """
            INSERT INTO files (
                path, size, modified_ns, seen, status
            )
            VALUES (?, ?, ?, 1, 'new')

            ON CONFLICT(path) DO UPDATE SET
                status = CASE
                    WHEN files.status = 'missing'
                    THEN 'modified'

                    WHEN files.status = 'new'
                    THEN 'new'

                    WHEN files.size != excluded.size
                      OR files.modified_ns != excluded.modified_ns
                    THEN 'modified'

                    ELSE files.status
                END,

                size = excluded.size,
                modified_ns = excluded.modified_ns,
                seen = 1
        """

        with self.connect() as conn:

            conn.execute(
                "UPDATE files SET seen = 0"
            )

            batch = []

            for record in self.scan_files():

                batch.append(record)

                if len(batch) >= 10000:
                    conn.executemany(statement, batch)
                    batch.clear()

            if batch:
                conn.executemany(statement, batch)

            conn.execute("""
                UPDATE files
                SET status = 'missing'
                WHERE seen = 0
            """)

            rows = conn.execute("""
                SELECT status, COUNT(*)
                FROM files
                GROUP BY status
            """).fetchall()

            counts = dict(rows)

        return {
            "new": counts.get("new", 0),
            "modified": counts.get("modified", 0),
            "missing": counts.get("missing", 0),
            "processed": counts.get("processed", 0),
        }

    def pending_files(self):

        with self.connect() as conn:

            cursor = conn.execute("""
                SELECT path, size, modified_ns, status
                FROM files
                WHERE status IN ('new', 'modified')
                ORDER BY path
            """)

            for path, size, modified_ns, status in cursor:

                yield {
                    "path": str(config.raw_dir / path),
                    "relative_path": path,
                    "size": size,
                    "modified_ns": modified_ns,
                    "status": status,
                }

    def mark_processed(
        self,
        relative_path: str,
        size: int,
        modified_ns: int,
    ) -> bool:

        with self.connect() as conn:

            cursor = conn.execute("""
                UPDATE files
                SET status = 'processed'
                WHERE path = ?
                  AND size = ?
                  AND modified_ns = ?
                  AND status IN ('new', 'modified')
            """, (
                relative_path,
                size,
                modified_ns,
            ))

            return cursor.rowcount == 1
