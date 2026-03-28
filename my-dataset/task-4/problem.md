Task: Implement Job Scheduler

Implement a class:

JobScheduler()

Methods:

schedule(job_id: str, start_time: int, duration: int)
- Schedule a job starting at start_time for duration

run(current_time: int) -> List[str]
- Return list of job_ids that should run at