
import hashlib

import numpy as np
import pandas as pd

from processing.netcdf_reader import (
    NetCDFReader,
    decode_text,
)


class DataNormalizer:

    @staticmethod
    def scalar(value, default=None):

        if value is None:
            return default

        array = np.asarray(value)

        if array.size != 1:
            return default

        return array.reshape(-1)[0]

    @staticmethod
    def numeric(value):

        try:
            result = float(
                DataNormalizer.scalar(value)
            )

            return result if np.isfinite(result) else None

        except (ValueError, TypeError):
            return None

    @staticmethod
    def integer(value):

        result = DataNormalizer.numeric(value)

        return int(result) if result is not None else None

    @staticmethod
    def timestamp(value):

        value = DataNormalizer.scalar(value)

        if value is None:
            return None

        timestamp = pd.to_datetime(
            value,
            utc=True,
            errors="coerce",
        )

        return timestamp if pd.notna(timestamp) else None

    @staticmethod
    def normalize_longitude(value):

        if value is None:
            return None

        if not -180 <= value <= 360:
            return None

        return ((value + 180) % 360) - 180

    @staticmethod
    def profile_metadata(
        dataset,
        profile_index,
        source_file,
    ):

        def get(name, default=None):

            return NetCDFReader.profile_value(
                dataset,
                name,
                profile_index,
                default,
            )

        float_id = decode_text(
            get("PLATFORM_NUMBER", "")
        )

        cycle = DataNormalizer.integer(
            get("CYCLE_NUMBER")
        )

        direction = decode_text(
            get("DIRECTION", "")
        )

        latitude = DataNormalizer.numeric(
            get("LATITUDE")
        )

        longitude = DataNormalizer.normalize_longitude(
            DataNormalizer.numeric(get("LONGITUDE"))
        )

        timestamp = DataNormalizer.timestamp(
            get("JULD")
        )

        identity = (
            f"{float_id}|{cycle}|{direction}"
        )

        if not float_id or cycle is None:
            identity = (
                f"{source_file}|{profile_index}"
            )

        profile_id = hashlib.sha256(
            identity.encode("utf-8")
        ).hexdigest()[:32]

        return {
            "profile_id": profile_id,
            "float_id": float_id,
            "cycle_number": cycle,
            "direction": direction,
            "profile_index": profile_index,
            "timestamp": timestamp,
            "latitude": latitude,
            "longitude": longitude,
            "position_qc": decode_text(
                get("POSITION_QC", "")
            ),
            "time_qc": decode_text(
                get("JULD_QC", "")
            ),
            "data_mode": decode_text(
                get("DATA_MODE", "")
            ),
            "platform_type": decode_text(
                get("PLATFORM_TYPE", "")
            ),
            "source_file": source_file,
            "year": (
                timestamp.year
                if timestamp is not None
                else None
            ),
        }
