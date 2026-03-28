from collections import deque

user_requests = {}

def allow_request(user_id, timestamp):
    if user_id not in user_requests:
        user_requests[user_id] = deque()

    q = user_requests[user_id]

    # remove requests older than 9 seconds
    while q and q[0] <= timestamp - 9:
        q.popleft()

    if len(q) < 3:
        q.append(timestamp)
        return True

    return False