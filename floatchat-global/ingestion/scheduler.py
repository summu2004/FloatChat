
import logging
import signal
import threading
import time

from ingestion.config import config
from ingestion.sync import (
    ArgoSync,
    SyncAlreadyRunning,
    configure_logging,
)


logger = logging.getLogger(__name__)


class ArgoScheduler:

    def __init__(self):

        self.stop_event = threading.Event()

        self.sync = ArgoSync()

        self.interval = config.sync_interval

    def stop(self, signum=None, frame=None):

        logger.info(
            "Shutdown requested. "
            "Waiting for active synchronization."
        )

        self.stop_event.set()

    def start(self):

        signal.signal(signal.SIGINT, self.stop)
        signal.signal(signal.SIGTERM, self.stop)

        logger.info(
            "ARGO scheduler started. Interval: %d seconds.",
            self.interval,
        )

        while not self.stop_event.is_set():

            started = time.monotonic()

            try:

                self.sync.run()

            except SyncAlreadyRunning:

                logger.info(
                    "Synchronization already running."
                )

            except Exception:

                logger.exception(
                    "Scheduled synchronization failed."
                )

            elapsed = time.monotonic() - started

            wait_time = max(
                1,
                self.interval - elapsed,
            )

            if elapsed >= self.interval:
                wait_time = 60

            logger.info(
                "Next synchronization in %.0f seconds.",
                wait_time,
            )

            self.stop_event.wait(wait_time)

        logger.info("ARGO scheduler stopped.")


def main():

    configure_logging()

    scheduler = ArgoScheduler()

    scheduler.start()


if __name__ == "__main__":
    main()
