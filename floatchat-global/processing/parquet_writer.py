
import hashlib
import json
import os
import shutil
import uuid
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from ingestion.config import config


PROFILE_SCHEMA = pa.schema([
    ("profile_id", pa.string()),
    ("float_id", pa.string()),
    ("cycle_number", pa.int32()),
    ("direction", pa.string()),
    ("profile_index", pa.int32()),
    ("timestamp", pa.timestamp("us", tz="UTC")),
    ("latitude", pa.float64()),
    ("longitude", pa.float64()),
    ("position_qc", pa.string()),
    ("time_qc", pa.string()),
    ("data_mode", pa.string()),
    ("platform_type", pa.string()),
    ("source_file", pa.string()),
    ("year", pa.int16()),
    ("position_valid", pa.bool_()),
    ("time_valid", pa.bool_()),
    ("max_pressure_dbar", pa.float64()),
    ("has_deep_observations", pa.bool_()),
])


MEASUREMENT_SCHEMA = pa.schema([
    ("profile_id", pa.string()),
    ("profile_index", pa.int32()),
    ("float_id", pa.string()),
    ("timestamp", pa.timestamp("us", tz="UTC")),
    ("latitude", pa.float64()),
    ("longitude", pa.float64()),
    ("year", pa.int16()),
    ("level_index", pa.int32()),
    ("parameter", pa.string()),
    ("pressure_dbar", pa.float64()),
    ("pressure_valid", pa.bool_()),
    ("depth_m", pa.float64()),
    ("raw_value", pa.float64()),
    ("raw_qc", pa.string()),
    ("adjusted_value", pa.float64()),
    ("adjusted_qc", pa.string()),
    ("adjusted_error", pa.float64()),
    ("value", pa.float64()),
    ("qc", pa.string()),
    ("value_source", pa.string()),
    ("data_mode", pa.string()),
    ("is_valid", pa.bool_()),
    ("is_deep_observation", pa.bool_()),
    ("usable_for_depth_analysis", pa.bool_()),
    ("units", pa.string()),
    ("source_file", pa.string()),
])


class ParquetWriter:

    def __init__(self):

        self.root = (
            config.data_root
            / "processed"
            / "sources"
        )

        self.root.mkdir(
            parents=True,
            exist_ok=True,
        )

    @staticmethod
    def source_key(source_file):

        return hashlib.sha256(
            source_file.encode("utf-8")
        ).hexdigest()

    @staticmethod
    def write_table(
        frame,
        destination,
        schema,
    ):

        if frame.empty:

            table = pa.Table.from_batches(
                [],
                schema=schema,
            )

        else:

            table = pa.Table.from_pandas(
                frame,
                schema=schema,
                preserve_index=False,
                safe=True,
            )

        pq.write_table(
            table,
            destination,
            compression="zstd",
            compression_level=3,
            use_dictionary=True,
            write_statistics=True,
            row_group_size=65536,
        )

    def publish(
        self,
        source_file,
        profiles,
        core,
        bgc,
        fingerprint,
    ):

        key = self.source_key(source_file)

        source_dir = self.root / key[:2] / key

        source_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        generation = uuid.uuid4().hex

        output_dir = source_dir / generation

        output_dir.mkdir()

        try:

            self.write_table(
                profiles,
                output_dir / "profiles.parquet",
                PROFILE_SCHEMA,
            )

            self.write_table(
                core,
                output_dir / "core.parquet",
                MEASUREMENT_SCHEMA,
            )

            self.write_table(
                bgc,
                output_dir / "bgc.parquet",
                MEASUREMENT_SCHEMA,
            )

            manifest = {
                "source_file": source_file,
                "generation": generation,
                "fingerprint": fingerprint,
                "profiles": len(profiles),
                "core_measurements": len(core),
                "bgc_measurements": len(bgc),
            }

            temporary = (
                source_dir
                / f".current-{generation}.json"
            )

            temporary.write_text(
                json.dumps(manifest),
                encoding="utf-8",
            )

            os.replace(
                temporary,
                source_dir / "current.json",
            )

            return manifest

        except Exception:

            shutil.rmtree(
                output_dir,
                ignore_errors=True,
            )

            raise
