
import argparse
import fcntl
import json
import logging
import sys
import time

from contextlib import contextmanager
from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler

from ingestion.config import config
from ingestion.downloader import ArgoDownloader
from ingestion.change_detector import ChangeDetector


logger = logging.getLogger(__name__)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def configure_logging():

    config.initialize()

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        ),
        handlers=[
            RotatingFileHandler(
                config.logs_dir / "ingestion.log",
                maxBytes=10 * 1024 * 1024,
                backupCount=5,
            ),
            logging.StreamHandler(sys.stdout),
        ],
    )


class SyncAlreadyRunning(RuntimeError):
    pass


@contextmanager
def synchronization_lock():

    with config.lock_file.open("a+") as lock:

        try:
            fcntl.flock(
                lock.fileno(),
                fcntl.LOCK_EX | fcntl.LOCK_NB,
            )

        except BlockingIOError:
            raise SyncAlreadyRunning(
                "Another synchronization is running."
            )

        try:
            yield

        finally:
            fcntl.flock(
                lock.fileno(),
                fcntl.LOCK_UN,
            )


def read_status() -> dict:

    if not config.status_file.exists():
        return {}

    try:
        return json.loads(
            config.status_file.read_text()
        )

    except (OSError, json.JSONDecodeError):
        return {}


def save_status(status: dict):

    temporary = config.status_file.with_suffix(".tmp")

    temporary.write_text(
        json.dumps(status, indent=4),
        encoding="utf-8",
    )

    temporary.replace(config.status_file)


class ArgoSync:

    def __init__(self):

        config.initialize()

        self.downloader = ArgoDownloader()

    def run(
        self,
        dry_run: bool = False
    ) -> dict:

        with synchronization_lock():

            if dry_run:

                self.downloader.download(
                    dry_run=True
                )

                return {"status": "dry_run_completed"}

            previous = read_status()

            started_at = utc_now()
            start_time = time.monotonic()

            status = {
                "status": "running",
                "started_at": started_at,
                "last_successful_sync": previous.get(
                    "last_successful_sync"
                ),
            }

            save_status(status)

            try:

                logger.info(
                    "Starting global ARGO synchronization."
                )

                self.downloader.download()

                detector = ChangeDetector()

                changes = detector.detect_changes()

                completed_at = utc_now()

                status.update({
                    "status": "success",
                    "completed_at": completed_at,
                    "last_successful_sync": completed_at,
                    "duration_seconds": round(
                        time.monotonic() - start_time, 2
                    ),
                    "changes": changes,
                })

                save_status(status)

                logger.info(
                    "Synchronization completed: %s",
                    changes,
                )

                return status

            except Exception as error:

                status.update({
                    "status": "failed",
                    "completed_at": utc_now(),
                    "error": str(error),
                    "duration_seconds": round(
                        time.monotonic() - start_time, 2
                    ),
                })

                save_status(status)

                logger.exception(
                    "Synchronization failed."
                )

                raise


def main():

    parser = argparse.ArgumentParser(
        description="FloatChat Global ARGO ingestion"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without downloading",
    )

    args = parser.parse_args()

    configure_logging()

    try:

        result = ArgoSync().run(
            dry_run=args.dry_run
        )

        print(json.dumps(result, indent=4))

    except SyncAlreadyRunning as error:

        logger.warning("%s", error)
        sys.exit(2)

    except Exception:
        sys.exit(1)


if __name__ == "__main__":
    main()
