
import logging
from contextlib import contextmanager
from pathlib import Path

import numpy as np
import xarray as xr


logger = logging.getLogger(__name__)


def decode_text(value) -> str:

    array = np.asarray(value).ravel()

    parts = []

    for item in array:
        if isinstance(item, (bytes, np.bytes_)):
            parts.append(
                item.decode("utf-8", errors="replace")
            )
        else:
            parts.append(str(item))

    return "".join(parts).replace("\x00", "").strip()


class NetCDFReader:

    @contextmanager
    def open(self, path: str | Path):

        path = Path(path)

        if not path.is_file():
            raise FileNotFoundError(path)

        dataset = xr.open_dataset(
            path,
            engine="netcdf4",
            decode_cf=True,
            mask_and_scale=True,
            cache=False,
        )

        try:
            yield dataset

        finally:
            dataset.close()

    @staticmethod
    def is_profile(dataset: xr.Dataset) -> bool:

        return (
            "N_PROF" in dataset.sizes
            and "N_LEVELS" in dataset.sizes
            and "PRES" in dataset.variables
        )

    @staticmethod
    def get_profile_count(dataset: xr.Dataset) -> int:

        return dataset.sizes.get("N_PROF", 0)

    @staticmethod
    def get_level_count(dataset: xr.Dataset) -> int:

        return dataset.sizes.get("N_LEVELS", 0)

    @staticmethod
    def profile_value(
        dataset,
        variable,
        profile_index,
        default=None,
    ):

        if variable not in dataset:
            return default

        data = dataset[variable]

        if "N_PROF" in data.dims:
            data = data.isel(N_PROF=profile_index)

        return data.values

    @staticmethod
    def numeric_levels(
        dataset,
        variable,
        profile_index,
    ):

        count = dataset.sizes["N_LEVELS"]

        if variable not in dataset:
            return np.full(count, np.nan)

        data = dataset[variable]

        if "N_PROF" in data.dims:
            data = data.isel(N_PROF=profile_index)

        values = np.asarray(
            data.values,
            dtype=np.float64,
        ).reshape(-1)

        if len(values) != count:
            raise ValueError(
                f"Invalid dimensions for {variable}"
            )

        return values

    @staticmethod
    def quality_levels(
        dataset,
        variable,
        profile_index,
    ):

        count = dataset.sizes["N_LEVELS"]

        if variable not in dataset:
            return np.full(count, "", dtype="U1")

        data = dataset[variable]

        if "N_PROF" in data.dims:
            data = data.isel(N_PROF=profile_index)

        values = np.asarray(data.values).reshape(-1)

        if len(values) != count:
            raise ValueError(
                f"Invalid QC dimensions for {variable}"
            )

        return np.array([
            decode_text(value)
            for value in values
        ], dtype="U1")
