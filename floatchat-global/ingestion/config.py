
import os
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class IngestionConfig:
    data_root: Path = field(
        default_factory=lambda: Path(
            os.getenv("ARGO_DATA_ROOT", "./floatchat-data")
        ).expanduser().resolve()
    )

    remote_source: str = field(
        default_factory=lambda: os.getenv(
            "ARGO_RSYNC_SOURCE",
            "vdmzrs.ifremer.fr::argo/"
        )
    )

    sync_interval: int = 900
    max_retries: int = 3
    retry_delay: int = 60
    connection_timeout: int = 60
    io_timeout: int = 300

    # Preserve at least 20 GB of free storage.
    minimum_free_space: int = 20 * 1024**3

    @property
    def raw_dir(self) -> Path:
        return self.data_root / "raw"

    @property
    def state_dir(self) -> Path:
        return self.data_root / "state"

    @property
    def logs_dir(self) -> Path:
        return self.data_root / "logs"

    @property
    def manifest_file(self) -> Path:
        return self.state_dir / "argo_manifest.sqlite"

    @property
    def status_file(self) -> Path:
        return self.state_dir / "sync_status.json"

    @property
    def lock_file(self) -> Path:
        return self.state_dir / "sync.lock"

    def initialize(self) -> None:
        for directory in (
            self.raw_dir,
            self.state_dir,
            self.logs_dir,
        ):
            directory.mkdir(parents=True, exist_ok=True)


config = IngestionConfig()
