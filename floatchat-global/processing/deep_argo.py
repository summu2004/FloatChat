
import gsw
import numpy as np
import pandas as pd


class DeepArgoProcessor:

    @staticmethod
    def add_depth(
        measurements: pd.DataFrame,
    ) -> pd.DataFrame:

        if measurements.empty:
            return measurements

        result = measurements.copy()

        pressure = pd.to_numeric(
            result["pressure_dbar"],
            errors="coerce",
        ).to_numpy(dtype=float)

        latitude = pd.to_numeric(
            result["latitude"],
            errors="coerce",
        ).to_numpy(dtype=float)

        depth = np.full(
            len(result),
            np.nan,
            dtype=np.float64,
        )

        valid = (
            np.isfinite(pressure)
            & np.isfinite(latitude)
            & (pressure >= 0)
            & (np.abs(latitude) <= 90)
            & result["pressure_valid"].to_numpy()
        )

        depth[valid] = -gsw.z_from_p(
            pressure[valid],
            latitude[valid],
        )

        result["depth_m"] = depth

        # Indicates observations below 2,000 dbar.
        # Does not classify the instrument itself.
        result["is_deep_observation"] = (
            (pressure > 2000)
            & result["pressure_valid"].to_numpy()
        )

        return result

    @staticmethod
    def summarize_profiles(
        profiles,
        measurements,
    ):

        if profiles.empty:
            return profiles

        result = profiles.copy()

        if measurements.empty:

            result["max_pressure_dbar"] = np.nan
            result["has_deep_observations"] = False

            return result

        valid = measurements[
            measurements["pressure_valid"]
        ]

        summary = valid.groupby(
            ["profile_id", "profile_index"],
            as_index=False,
        ).agg(
            max_pressure_dbar=(
                "pressure_dbar", "max"
            )
        )

        result = result.merge(
            summary,
            on=["profile_id", "profile_index"],
            how="left",
        )

        result["has_deep_observations"] = (
            result["max_pressure_dbar"] > 2000
        )

        return result
