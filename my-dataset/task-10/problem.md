Task 10: Distributed Job Scheduler

Design a distributed job scheduler supporting:
- Add job with execution time
- Execute jobs in order
- Retry failed jobs
- Support worker nodes

Methods:
- add_job(job_id, run_at, func)
- run_pending()
- retry_failed()
"""