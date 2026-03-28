from app import SmartRateLimiter

def test_normal_user():
    rl = SmartRateLimiter(2, 10)

    assert rl.allow("u1", 1) == True
    assert rl.allow("u1", 2) == True
    assert rl.allow("u1", 3) == False


def test_priority_user():
    rl = SmartRateLimiter(2, 10)
    rl.set_priority("u1", 10)

    assert rl.allow("u1", 1) == True
    assert rl.allow("u1", 2) == True
    assert rl.allow("u1", 3) == True
    assert rl.allow("u1", 4) == True
    assert rl.allow("u1", 5) == False


def test_expiry():
    rl = SmartRateLimiter(2, 5)

    assert rl.allow("u1", 1) == True
    assert rl.allow("u1", 2) == True
    assert rl.allow("u1", 7) == True