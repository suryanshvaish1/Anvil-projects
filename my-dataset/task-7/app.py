class SessionManager:
    def __init__(self, expiry_time: int):
        self.expiry_time = expiry_time
        self.sessions = {}
        # session_id -> {user, last_activity, score}

    def _cleanup(self, timestamp: int):
        expired = []
        for sid in self.sessions:
            last = self.sessions[sid]["last_activity"]
            if last + self.expiry_time <= timestamp:
                expired.append(sid)

        for sid in expired:
            del self.sessions[sid]

    def create_session(self, user_id: str, session_id: str, timestamp: int):
        self._cleanup(timestamp)

        self.sessions[session_id] = {
            "user": user_id,
            "last_activity": timestamp,
            "score": 0
        }

    def record_activity(self, session_id: str, timestamp: int, score: int):
        self._cleanup(timestamp)

        if session_id not in self.sessions:
            return

        self.sessions[session_id]["last_activity"] = timestamp
        self.sessions[session_id]["score"] += score

    def get_active_sessions(self, timestamp: int):
        self._cleanup(timestamp)
        return list(self.sessions.keys())

    def get_top_k_sessions(self, k: int, timestamp: int):
        self._cleanup(timestamp)

        sessions_list = []
        for sid, data in self.sessions.items():
            sessions_list.append((sid, data["score"]))

        sessions_list.sort(key=lambda x: (-x[1], x[0]))

        return [sid for sid, _ in sessions_list[:k]]