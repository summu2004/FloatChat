
import pandas as pd


class Deduplicator:

    @staticmethod
    def profiles(
        frame: pd.DataFrame,
    ) -> pd.DataFrame:

        if frame.empty:
            return frame

        return frame.drop_duplicates(
            subset=[
                "source_file",
                "profile_index",
            ],
            keep="last",
        ).reset_index(drop=True)

    @staticmethod
    def measurements(
        frame: pd.DataFrame,
    ) -> pd.DataFrame:

        if frame.empty:
            return frame

        return frame.drop_duplicates(
            subset=[
                "source_file",
                "profile_index",
                "parameter",
                "level_index",
            ],
            keep="last",
        ).reset_index(drop=True)
