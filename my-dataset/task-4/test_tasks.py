import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import JobScheduler

def test_single_job():
    js = JobScheduler()
    js.schedule("job1", 1, 5)
    assert js.run(1) == ["job1"]

def test_job_running_in_window():
    js = JobScheduler()
    js.schedule("job1", 1, 5)
    assert js.run(3) == ["job1"]

def test_job_finished():
    js = JobScheduler()
    js.schedule("job1", 1, 5)
    assert js.run(7) == []

def test_multiple_jobs():
    js = JobScheduler()
    js.schedule("job1", 1, 5)
    js.schedule("job2", 2, 3)
    assert sorted(js.run(3)) == ["job1", "job2"]

def test_overlap_jobs():
    js = JobScheduler()
    js.schedule("job1", 1, 5)
    js.schedule("job2", 4, 3)
    assert sorted(js.run(4)) == ["job1", "job2"]

def test_no_jobs():
    js = JobScheduler()
    assert js.run(10) == []