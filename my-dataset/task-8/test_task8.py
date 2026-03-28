import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app import AutocompleteSystem


def test_basic():
    system = AutocompleteSystem(
        ["i love you", "island", "ironman", "i love leetcode"],
        [5, 3, 2, 2]
    )

    assert system.input('i') == ["i love you", "island", "i love leetcode"]
    assert system.input(' ') == ["i love you", "i love leetcode"]
    assert system.input('a') == []
    assert system.input('#') == []


def test_new_sentence():
    system = AutocompleteSystem(["abc"], [1])

    system.input('a')
    system.input('b')
    system.input('c')
    system.input('#')

    assert system.input('a') == ["abc"]


def test_ordering():
    system = AutocompleteSystem(["a", "ab", "abc"], [1, 2, 3])

    assert system.input('a') == ["abc", "ab", "a"]