from collections import defaultdict, deque

class SmartRateLimiter:
    def __init__(self, capacity: int, window: int):
        self.capacity = capacity
        self.window = window
        self.user_requests = defaultdict(deque)
        self.user_priority = {}

    def set_priority(self, user: str, priority: int):
        self.user_priority[user] = priority

    def allow(self, user: str, timestamp: int) -> bool:
        q = self.user_requests[user]

        # Remove expired requests
        while q and q[0] <= timestamp - self.window:
            q.popleft()

        # Priority logic
        if user in self.user_priority:
            allowed_capacity = self.capacity * 2
        else:
            allowed_capacity = self.capacity

        if len(q) < allowed_capacity:
            q.append(timestamp)
            return True

        return False