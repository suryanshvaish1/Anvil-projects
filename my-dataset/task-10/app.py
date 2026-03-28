import heapq
import time
from collections import deque

class Job:
    def __init__(self, job_id, run_at, func, retries=0):
        self.job_id = job_id
        self.run_at = run_at
        self.func = func
        self.retries = retries

    def __lt__(self, other):
        return self.run_at < other.run_at


class JobScheduler:
    def __init__(self):
        self.queue = []  # min-heap based on run_at
        self.failed = deque()

    def add_job(self, job_id, run_at, func):
        job = Job(job_id, run_at, func)
        heapq.heappush(self.queue, job)

    def run_pending(self):
        now = time.time()
        results = []

        while self.queue and self.queue[0].run_at <= now:
            job = heapq.heappop(self.queue)
            try:
                result = job.func()
                results.append((job.job_id, result))
            except Exception:
                job.retries += 1
                self.failed.append(job)

        return results

    def retry_failed(self):
        retry_jobs = list(self.failed)
        self.failed.clear()

        for job in retry_jobs:
            job.run_at = time.time() + 1  
            heapq.heappush(self.queue, job)

