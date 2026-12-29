
import numpy as np
import pandas as pd

from processing.netcdf_reader import NetCDFReader
from processing.normalizer import DataNormalizer
from processing.quality_control import QualityControl


CORE_PARAMETERS = (
    "PRES",
    "TEMP",
    "PSAL",
)


class CoreArgoProcessor:

    def extract_parameter(
        self,
        dataset,
        parameter,
        profile_index,
        metadata,
        pressure,
    ):

        selected = QualityControl.select_parameter(
            dataset,
            parameter,
            profile_index,
        )

        count = len(selected["value"])

        frame = pd.DataFrame({
            "profile_id": metadata["profile_id"],
            "profile_index": profile_index,
            "float_id": metadata["float_id"],
            "timestamp": metadata["timestamp"],
            "latitude": metadata["latitude"],
            "longitude": metadata["longitude"],
            "year": metadata["year"],
            "level_index": np.arange(
                count, dtype=np.int32
            ),
            "parameter": parameter,
            "pressure_dbar": pressure["value"],
            "pressure_valid": pressure["valid"],
            "raw_value": selected["raw"],
            "raw_qc": selected["raw_qc"],
            "adjusted_value": selected["adjusted"],
            "adjusted_qc": selected["adjusted_qc"],
            "adjusted_error": selected["adjusted_error"],
            "value": selected["value"],
            "qc": selected["qc"],
            "value_source": selected["source"],
            "data_mode": selected["data_mode"],
            "is_valid": selected["valid"],
            "units": dataset[parameter].attrs.get(
                "units", ""
            ),
            "source_file": metadata["source_file"],
        })

        return frame

    def process(
        self,
        dataset,
        source_file,
    ):

        profiles = []
        measurements = []

        count = NetCDFReader.get_profile_count(
            dataset
        )

        for profile_index in range(count):

            metadata = DataNormalizer.profile_metadata(
                dataset,
                profile_index,
                source_file,
            )

            profiles.append(metadata)

            pressure = QualityControl.select_parameter(
                dataset,
                "PRES",
                profile_index,
            )

            for parameter in CORE_PARAMETERS:

                if parameter not in dataset:
                    continue

                frame = self.extract_parameter(
                    dataset,
                    parameter,
                    profile_index,
                    metadata,
                    pressure,
                )

                measurements.append(frame)

        return (
            pd.DataFrame(profiles),
            pd.concat(
                measurements,
                ignore_index=True,
            ) if measurements else pd.DataFrame(),
        )
