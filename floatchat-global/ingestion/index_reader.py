
import csv
import gzip
from pathlib import Path
from typing import Iterator

from ingestion.config import config


class ArgoIndexReader:

    INDEX_FILES = {
        "core": "ar_index_global_prof.txt",
        "synthetic": "argo_synthetic-profile_index.txt",
        "biogeochemical": "argo_bio-profile_index.txt",
        "metadata": "ar_index_global_meta.txt",
        "trajectory": "ar_index_global_traj.txt",
        "technical": "ar_index_global_tech.txt",
    }

    def get_index_path(self, index_type: str) -> Path:

        if index_type not in self.INDEX_FILES:
            raise ValueError(
                f"Unsupported index type: {index_type}"
            )

        path = config.raw_dir / self.INDEX_FILES[index_type]

        if path.is_file():
            return path

        compressed = Path(str(path) + ".gz")

        if compressed.is_file():
            return compressed

        raise FileNotFoundError(
            f"ARGO index not found: {path}"
        )

    def read_index(
        self,
        index_type: str = "core"
    ) -> Iterator[dict]:

        path = self.get_index_path(index_type)

        opener = gzip.open if path.suffix == ".gz" else open

        with opener(
            path,
            "rt",
            encoding="utf-8-sig",
            newline="",
        ) as file:

            lines = (
                line for line in file
                if line.strip()
                and not line.startswith("#")
            )

            reader = csv.DictReader(lines)

            for row in reader:
                if row.get("file"):
                    yield row

    def get_profiles(
        self,
        index_type: str = "core"
    ) -> Iterator[dict]:

        for row in self.read_index(index_type):

            parts = row["file"].split("/")

            try:
                latitude = float(row["latitude"])
                longitude = float(row["longitude"])

                if not -90 <= latitude <= 90:
                    continue

                if not -180 <= longitude <= 180:
                    continue

                yield {
                    "file": row["file"],
                    "dac": parts[0],
                    "float_id": parts[1],
                    "date": row.get("date"),
                    "latitude": latitude,
                    "longitude": longitude,
                    "ocean": row.get("ocean"),
                    "profiler_type": row.get("profiler_type"),
                    "institution": row.get("institution"),
                    "date_update": row.get("date_update"),
                    "parameters": row.get("parameters"),
                }

            except (ValueError, TypeError, KeyError, IndexError):
                continue

    def count_records(
        self,
        index_type: str = "core"
    ) -> int:

        return sum(
            1 for _ in self.read_index(index_type)
        )
