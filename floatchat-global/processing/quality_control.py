
import numpy as np

from processing.netcdf_reader import (
    NetCDFReader,
    decode_text,
)


ACCEPTED_QC = {"1", "2"}


class QualityControl:

    @staticmethod
    def get_data_mode(
        dataset,
        parameter,
        profile_index,
    ) -> str:

        # BGC variables can have independent data modes.
        if (
            "PARAMETER_DATA_MODE" in dataset
            and "STATION_PARAMETERS" in dataset
        ):

            parameters = dataset[
                "STATION_PARAMETERS"
            ].isel(N_PROF=profile_index).values

            modes = dataset[
                "PARAMETER_DATA_MODE"
            ].isel(N_PROF=profile_index).values

            for name, mode in zip(parameters, modes):

                if decode_text(name) == parameter:
                    result = decode_text(mode)

                    if result in {"R", "A", "D"}:
                        return result

        mode = NetCDFReader.profile_value(
            dataset,
            "DATA_MODE",
            profile_index,
            "",
        )

        return decode_text(mode)

    @staticmethod
    def select_parameter(
        dataset,
        parameter,
        profile_index,
    ) -> dict:

        raw = NetCDFReader.numeric_levels(
            dataset,
            parameter,
            profile_index,
        )

        adjusted = NetCDFReader.numeric_levels(
            dataset,
            f"{parameter}_ADJUSTED",
            profile_index,
        )

        raw_qc = NetCDFReader.quality_levels(
            dataset,
            f"{parameter}_QC",
            profile_index,
        )

        adjusted_qc = NetCDFReader.quality_levels(
            dataset,
            f"{parameter}_ADJUSTED_QC",
            profile_index,
        )

        adjusted_error = NetCDFReader.numeric_levels(
            dataset,
            f"{parameter}_ADJUSTED_ERROR",
            profile_index,
        )

        mode = QualityControl.get_data_mode(
            dataset,
            parameter,
            profile_index,
        )

        count = len(raw)

        if mode in {"A", "D"}:

            selected = adjusted.copy()
            selected_qc = adjusted_qc.copy()

            source = np.full(
                count, "adjusted", dtype="U10"
            )

        else:

            selected = raw.copy()
            selected_qc = raw_qc.copy()

            source = np.full(
                count, "raw", dtype="U10"
            )

        valid = (
            np.isfinite(selected)
            & np.isin(
                selected_qc,
                list(ACCEPTED_QC),
            )
            & (mode in {"R", "A", "D"})
        )

        return {
            "raw": raw,
            "raw_qc": raw_qc,
            "adjusted": adjusted,
            "adjusted_qc": adjusted_qc,
            "adjusted_error": adjusted_error,
            "value": selected,
            "qc": selected_qc,
            "source": source,
            "data_mode": mode,
            "valid": valid,
        }
