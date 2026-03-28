class JobScheduler:

    def __init__(self):
        # store jobs as (name, start, end)
        self.jobs = []

    def schedule(self, name: str, start: int, duration: int):
        end = start + duration
        self.jobs.append((name, start, end))

    def run(self, time: int):
        result = []

        for name, start, end in self.jobs:
            if start <= time < end:
                result.append(name)

        return sorted(result)