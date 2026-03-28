from app import AutocompleteSystem
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))



def test_basic():
    ac = AutocompleteSystem(["hello", "hi"], [2, 1])
    assert ac.input("h") == ["hello", "hi"]

def test_top3_limit():
    ac = AutocompleteSystem(["a","ab","abc","abcd"], [1,2,3,4])
    assert ac.input("a") == ["abcd","abc","ab"]

def test_lex_order():
    ac = AutocompleteSystem(["abc","abd"], [2,2])
    assert ac.input("a") == ["abc","abd"]

def test_multiple_inputs():
    ac = AutocompleteSystem(["hello","hell","heaven"], [5,3,2])
    ac.input("h")
    result = ac.input("e")
    assert result == ["hello","hell","heaven"]

def test_add_new_sentence():
    ac = AutocompleteSystem(["hi"], [1])
    ac.input("h")
    ac.input("e")
    ac.input("#")
    result = ac.input("h")
    assert "he" in result

def test_reset_after_hash():
    ac = AutocompleteSystem(["hello"], [1])
    ac.input("h")
    ac.input("#")
    assert ac.input("h") == ["hello"]