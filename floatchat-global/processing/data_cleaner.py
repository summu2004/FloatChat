
import numpy as np
import pandas as pd


class DataCleaner:

    NUMERIC_COLUMNS = (
        "latitude",
        "longitude",
        "pressure_dbar",
        "depth_m",
        "raw_value",
        "adjusted_value",
        "adjusted_error",
        "value",
    )

    @staticmethod
    def clean_profiles(
        profiles: pd.DataFrame,
    ) -> pd.DataFrame:

        if profiles.empty:
            return profiles

        result = profiles.copy()

        result["latitude"] = pd.to_numeric(
            result["latitude"],
            errors="coerce",
        )

        result["longitude"] = pd.to_numeric(
            result["longitude"],
            errors="coerce",
        )

        result.loc[
            ~result["latitude"].between(-90, 90),
            "latitude",
        ] = np.nan

        result.loc[
            ~result["longitude"].between(-180, 180),
            "longitude",
        ] = np.nan

        result["timestamp"] = pd.to_datetime(
            result["timestamp"],
            utc=True,
            errors="coerce",
        )

        result["position_valid"] = (
            result["latitude"].notna()
            & result["longitude"].notna()
            & result["position_qc"].isin(["1", "2"])
        )

        result["time_valid"] = (
            result["timestamp"].notna()
            & result["time_qc"].isin(["1", "2"])
        )

        result["year"] = (
            result["timestamp"]
            .dt.year
            .astype("Int16")
        )

        return result

    @classmethod
    def clean_measurements(
        cls,
        measurements: pd.DataFrame,
    ) -> pd.DataFrame:

        if measurements.empty:
            return measurements

        result = measurements.copy()

        for column in cls.NUMERIC_COLUMNS:

            if column not in result:
                continue

            result[column] = pd.to_numeric(
                result[column],
                errors="coerce",
            ).replace(
                [np.inf, -np.inf],
                np.nan,
            )

        result.loc[
            ~result["latitude"].between(-90, 90),
            "latitude",
        ] = np.nan

        result.loc[
            ~result["longitude"].between(-180, 180),
            "longitude",
        ] = np.nan

        # Remove completely empty padded NetCDF levels.
        result = result.loc[
            result["raw_value"].notna()
            | result["adjusted_value"].notna()
        ].copy()

        result["is_valid"] = (
            result["is_valid"].fillna(False)
            & result["value"].notna()
        )

        result["usable_for_depth_analysis"] = (
            result["is_valid"]
            & result["pressure_valid"]
            & result["pressure_dbar"].notna()
        )

        result["timestamp"] = pd.to_datetime(
            result["timestamp"],
            utc=True,
            errors="coerce",
        )

        result["year"] = (
            result["timestamp"]
            .dt.year
            .astype("Int16")
        )

        return result.reset_index(drop=True)
