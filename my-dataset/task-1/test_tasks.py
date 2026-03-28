import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import allow_request, user_requests


def setup_function():
    user_requests.clear()


def test_first_request():
    assert allow_request("u1", 1) == True


def test_limit():
    allow_request("u1", 1)
    allow_request("u1", 2)
    allow_request("u1", 3)
    assert allow_request("u1", 4) == False


def test_reset_window():
    allow_request("u1", 1)
    allow_request("u1", 2)
    allow_request("u1", 3)
    assert allow_request("u1", 12) == True


def test_multiple_users():
    assert allow_request("u1", 1) == True
    assert allow_request("u2", 1) == True


def test_edge_case():
    allow_request("u1", 1)
    allow_request("u1", 2)
    allow_request("u1", 3)
    assert allow_request("u1", 10) == True


def test_independent_window():
    allow_request("u1", 1)
    allow_request("u1", 2)
    allow_request("u1", 3)
    assert allow_request("u1", 15) == True