from app import SessionManager

def test_basic_session():
    sm = SessionManager(10)

    sm.create_session("u1", "s1", 1)
    sm.create_session("u2", "s2", 2)

    assert set(sm.get_active_sessions(3)) == {"s1", "s2"}


def test_expiry():
    sm = SessionManager(5)

    sm.create_session("u1", "s1", 1)
    assert sm.get_active_sessions(7) == []  # expired


def test_activity_update():
    sm = SessionManager(10)

    sm.create_session("u1", "s1", 1)
    sm.record_activity("s1", 5, 10)

    assert sm.get_top_k_sessions(1, 6) == ["s1"]


def test_multiple_sessions():
    sm = SessionManager(10)

    sm.create_session("u1", "s1", 1)
    sm.create_session("u2", "s2", 2)

    sm.record_activity("s1", 3, 5)
    sm.record_activity("s2", 4, 10)

    assert sm.get_top_k_sessions(2, 5) == ["s2", "s1"]