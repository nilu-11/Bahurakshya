from __future__ import annotations

from apscheduler.schedulers.blocking import BlockingScheduler


def ingest_job() -> None:
    print("Ingestion job triggered")


def preprocess_job() -> None:
    print("Preprocessing job triggered")


def main() -> None:
    scheduler = BlockingScheduler(timezone="Asia/Kathmandu")
    scheduler.add_job(ingest_job, "interval", minutes=30, id="ingest_job")
    scheduler.add_job(preprocess_job, "interval", hours=1, id="preprocess_job")
    scheduler.start()


if __name__ == "__main__":
    main()
