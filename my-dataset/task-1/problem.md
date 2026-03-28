Task: Implement Rate Limiter

Implement:

allow_request(user_id: str, timestamp: int) -> bool

Rules:
1. Each user can make at most 3 requests in a 10-second window
2. If limit exceeded → return False
3. Otherwise → return True
4. Requests older than 10 seconds should not count

Constraints:
- Efficient solution required
- Must support multiple users independently