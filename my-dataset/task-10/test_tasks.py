import time
from app import JobScheduler


def test_scheduler_execution():
    scheduler = JobScheduler()

    scheduler.add_job("job1", time.time(), lambda: "done")
    results = scheduler.run_pending()

    assert results == [("job1", "done")]


def test_scheduler_retry():
    scheduler = JobScheduler()

    def fail():
        raise Exception("fail")

    scheduler.add_job("job2", time.time(), fail)
    scheduler.run_pending()

    assert len(scheduler.failed) == 1

    scheduler.retry_failed()
    assert len(scheduler.queue) == 1

# =========================
# task-10/parser.py
# =========================
import json


def parse_jobs(file_path):
    with open(file_path, "r") as f:
        return json.load(f)
