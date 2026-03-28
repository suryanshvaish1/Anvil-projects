# Task 6: Smart Rate Limiter with Priority Boost

Design a rate limiter with an additional priority system.

Each user has:
- a request limit (capacity)
- a time window
- a priority score

Rules:
1. Normal users follow standard rate limiting
2. High-priority users (priority >= 10):
   - can exceed the limit by 2 extra requests
3. Requests expire after `window` seconds
4. If user exceeds allowed requests → reject

Implement:

class SmartRateLimiter:
    def __init__(self, capacity: int, window: int):
        pass

    def set_priority(self, user_id: str, priority: int):
        pass

    def allow(self, user_id: str, timestamp: int) -> bool:
        pass