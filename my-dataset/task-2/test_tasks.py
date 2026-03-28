import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import LRUCache


def setup_function():
    pass


def test_basic_put_get():
    cache = LRUCache(2)
    cache.put(1, 1)
    assert cache.get(1) == 1


def test_eviction():
    cache = LRUCache(2)
    cache.put(1,1)
    cache.put(2,2)
    cache.put(3,3)
    assert cache.get(1) == -1


def test_update_existing():
    cache = LRUCache(2)
    cache.put(1,1)
    cache.put(1,10)
    assert cache.get(1) == 10


def test_recent_usage():
    cache = LRUCache(2)
    cache.put(1,1)
    cache.put(2,2)
    cache.get(1)
    cache.put(3,3)
    assert cache.get(2) == -1


def test_capacity_one():
    cache = LRUCache(1)
    cache.put(1,1)
    cache.put(2,2)
    assert cache.get(1) == -1
    assert cache.get(2) == 2


def test_multiple_operations():
    cache = LRUCache(2)
    cache.put(1,1)
    cache.put(2,2)
    assert cache.get(1) == 1
    cache.put(3,3)
    assert cache.get(2) == -1
    cache.put(4,4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4