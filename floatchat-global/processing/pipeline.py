
import argparse
import fcntl
import logging
import os

from concurrent.futures import (
    ProcessPoolExecutor,
    wait,
    FIRST_COMPLETED,
)

from contextlib import contextmanager
from pathlib import Path

import pandas as pd

from ingestion.config import config
from ingestion.change_detector import ChangeDetector

from processing.netcdf_reader import NetCDFReader
from processing.core_argo import CoreArgoProcessor
from processing.bgc_argo import BGCArgoProcessor
from processing.deep_argo import DeepArgoProcessor
from processing.data_cleaner import DataCleaner
from processing.deduplication import Deduplicator
from processing.parquet_writer import ParquetWriter


logger = logging.getLogger(__name__)


def configure_logging():

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s | %(levelname)s | "
            "%(message)s"
        ),
    )


@contextmanager
def processing_lock():

    config.initialize()

    lock_path = (
        config.state_dir / "processing.lock"
    )

    with lock_path.open("a+") as lock:

        fcntl.flock(
            lock.fileno(),
            fcntl.LOCK_EX | fcntl.LOCK_NB,
        )

        try:
            yield

        finally:
            fcntl.flock(
                lock.fileno(),
                fcntl.LOCK_UN,
            )


def fingerprint(path):

    stat = Path(path).stat()

    return {
        "size": stat.st_size,
        "modified_ns": stat.st_mtime_ns,
    }


def process_file(record):

    path = Path(record["path"])

    source_file = record["relative_path"]

    expected = {
        "size": record["size"],
        "modified_ns": record["modified_ns"],
    }

    if fingerprint(path) != expected:
        raise RuntimeError(
            f"Source changed before processing: {path}"
        )

    # Use individual profile files rather than aggregate
    # float files that contain duplicate measurements.
    if (
        "profiles" not in Path(source_file).parts
        or not path.name.endswith(".nc")
    ):

        return {
            "record": record,
            "status": "skipped",
        }

    reader = NetCDFReader()

    with reader.open(path) as dataset:

        if not reader.is_profile(dataset):

            return {
                "record": record,
                "status": "skipped",
            }

        profiles, core = CoreArgoProcessor().process(
            dataset,
            source_file,
        )

        bgc = BGCArgoProcessor().process(
            dataset,
            source_file,
        )

    profiles = DataCleaner.clean_profiles(
        profiles
    )

    core = DeepArgoProcessor.add_depth(core)
    bgc = DeepArgoProcessor.add_depth(bgc)

    core = DataCleaner.clean_measurements(core)
    bgc = DataCleaner.clean_measurements(bgc)

    profiles = Deduplicator.profiles(profiles)
    core = Deduplicator.measurements(core)
    bgc = Deduplicator.measurements(bgc)

    combined = pd.concat(
        [core, bgc],
        ignore_index=True,
    )

    profiles = DeepArgoProcessor.summarize_profiles(
        profiles,
        combined,
    )

    if fingerprint(path) != expected:

        raise RuntimeError(
            f"Source changed during processing: {path}"
        )

    manifest = ParquetWriter().publish(
        source_file,
        profiles,
        core,
        bgc,
        expected,
    )

    return {
        "record": record,
        "status": "processed",
        "manifest": manifest,
    }


class ProcessingPipeline:

    def __init__(self, workers=4):

        self.workers = max(1, workers)

        self.detector = ChangeDetector()

    def acknowledge(self, result):

        record = result["record"]

        if fingerprint(record["path"]) != {
            "size": record["size"],
            "modified_ns": record["modified_ns"],
        }:
            return False

        return self.detector.mark_processed(
            record["relative_path"],
            record["size"],
            record["modified_ns"],
        )

    def run(self, limit=None):

        stats = {
            "processed": 0,
            "skipped": 0,
            "failed": 0,
            "stale": 0,
        }

        records = iter(
            self.detector.pending_files()
        )

        pending = {}

        submitted = 0

        with ProcessPoolExecutor(
            max_workers=self.workers,
        ) as executor:

            def fill_queue():

                nonlocal submitted

                while len(pending) < self.workers * 2:

                    if (
                        limit is not None
                        and submitted >= limit
                    ):
                        break

                    record = next(records, None)

                    if record is None:
                        break

                    future = executor.submit(
                        process_file,
                        record,
                    )

                    pending[future] = record

                    submitted += 1

            try:

                fill_queue()

                while pending:

                    completed, _ = wait(
                        pending,
                        return_when=FIRST_COMPLETED,
                    )

                    for future in completed:

                        record = pending.pop(future)

                        try:

                            result = future.result()

                            if self.acknowledge(result):

                                stats[
                                    result["status"]
                                ] += 1

                            else:
                                stats["stale"] += 1

                        except Exception:

                            stats["failed"] += 1

                            logger.exception(
                                "Processing failed: %s",
                                record["relative_path"],
                            )

                    total = sum(stats.values())

                    if total % 100 == 0:

                        logger.info(
                            "Processing progress: %s",
                            stats,
                        )

                    fill_queue()

            finally:

                if hasattr(records, "close"):
                    records.close()

        logger.info(
            "Processing completed: %s",
            stats,
        )

        return stats


def main():

    configure_logging()

    parser = argparse.ArgumentParser(
        description="FloatChat scientific processing"
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=min(4, os.cpu_count() or 1),
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=None,
    )

    args = parser.parse_args()

    if args.workers < 1:
        parser.error("--workers must be positive")

    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")

    with processing_lock():

        pipeline = ProcessingPipeline(
            workers=args.workers
        )

        stats = pipeline.run(
            limit=args.limit
        )

    if stats["failed"] or stats["stale"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
