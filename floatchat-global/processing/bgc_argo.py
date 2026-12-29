
import pandas as pd

from processing.core_argo import (
    CoreArgoProcessor,
    CORE_PARAMETERS,
)

from processing.netcdf_reader import (
    NetCDFReader,
    decode_text,
)

from processing.normalizer import DataNormalizer
from processing.quality_control import QualityControl


class BGCArgoProcessor(CoreArgoProcessor):

    @staticmethod
    def discover_parameters(
        dataset,
        profile_index,
    ):

        if "STATION_PARAMETERS" in dataset:

            values = dataset[
                "STATION_PARAMETERS"
            ].isel(N_PROF=profile_index).values

            parameters = {
                decode_text(value)
                for value in values
            }

        else:

            parameters = {
                name
                for name in dataset.data_vars
                if f"{name}_QC" in dataset
            }

        return sorted(
            parameter
            for parameter in parameters
            if parameter
            and parameter not in CORE_PARAMETERS
            and parameter in dataset
            and "N_LEVELS" in dataset[parameter].dims
        )

    def process(
        self,
        dataset,
        source_file,
    ):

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

            pressure = QualityControl.select_parameter(
                dataset,
                "PRES",
                profile_index,
            )

            parameters = self.discover_parameters(
                dataset,
                profile_index,
            )

            for parameter in parameters:

                frame = self.extract_parameter(
                    dataset,
                    parameter,
                    profile_index,
                    metadata,
                    pressure,
                )

                measurements.append(frame)

        return (
            pd.concat(
                measurements,
                ignore_index=True,
            )
            if measurements
            else pd.DataFrame()
        )
