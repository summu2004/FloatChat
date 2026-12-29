
import logging
import shutil
import subprocess
import time

from ingestion.config import config


logger = logging.getLogger(__name__)


class ArgoDownloader:

    def check_storage(self) -> None:
        free_space = shutil.disk_usage(
            config.raw_dir
        ).free

        if free_space < config.minimum_free_space:
            raise RuntimeError(
                "Insufficient available storage."
            )

    def build_command(
        self,
        dry_run: bool = False
    ) -> list[str]:

        command = [
            "rsync",
            "-rt",
            "--partial-dir=.rsync-partial",
            "--human-readable",
            "--itemize-changes",
            "--stats",
            f"--contimeout={config.connection_timeout}",
            f"--timeout={config.io_timeout}",
            "--exclude=.rsync-partial/",
        ]

        if dry_run:
            command.append("--dry-run")

        command.extend([
            config.remote_source.rstrip("/") + "/",
            str(config.raw_dir) + "/",
        ])

        return command

    def download(
        self,
        dry_run: bool = False
    ) -> None:

        if not shutil.which("rsync"):
            raise RuntimeError("Rsync is not available.")

        for attempt in range(1, config.max_retries + 1):

            self.check_storage()

            logger.info(
                "Download attempt %d/%d",
                attempt,
                config.max_retries,
            )

            try:
                result = subprocess.run(
                    self.build_command(dry_run),
                    check=False,
                )

                if result.returncode == 0:
                    logger.info("Download completed.")
                    return

                raise RuntimeError(
                    f"Rsync exited with code "
                    f"{result.returncode}"
                )

            except (OSError, RuntimeError) as error:

                logger.error(
                    "Download failed: %s", error
                )

                if attempt == config.max_retries:
                    raise

                time.sleep(
                    config.retry_delay * attempt
                )
