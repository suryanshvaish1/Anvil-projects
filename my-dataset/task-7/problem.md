# Task 7: Session Manager with Auto-Cleanup & Activity Score

Design a session manager for a web application.

Each session:
- has a session_id
- belongs to a user
- has a last activity timestamp
- maintains an activity score

## Requirements

Implement:

class SessionManager:
    def __init__(self, expiry_time: int):
        # expiry_time in seconds

    def create_session(self, user_id: str, session_id: str, timestamp: int):
        # create a new session

    def record_activity(self, session_id: str, timestamp: int, score: int):
        # update last activity time
        # increase activity score

    def get_active_sessions(self, timestamp: int):
        # return list of active session_ids

    def get_top_k_sessions(self, k: int, timestamp: int):
        # return top k active sessions based on activity score

## Rules

1. A session expires if:
   last_activity + expiry_time <= current timestamp

2. Expired sessions must be removed automatically

3. If session does not exist → ignore activity

4. Sorting for top k:
   - higher activity score first
   - if tie → lexicographically smaller session_id first

## Constraints

- 1 <= expiry_time <= 10^5
- Number of operations <= 10^5