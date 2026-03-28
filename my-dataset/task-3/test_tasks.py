import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import FileSystem

def test_mkdir_and_ls():
    fs = FileSystem()
    fs.mkdir("/a/b")
    assert fs.ls("/a") == ["b"]

def test_file_creation():
    fs = FileSystem()
    fs.addContentToFile("/a.txt", "hello")
    assert fs.readContentFromFile("/a.txt") == "hello"

def test_append_content():
    fs = FileSystem()
    fs.addContentToFile("/a.txt", "hello")
    fs.addContentToFile("/a.txt", " world")
    assert fs.readContentFromFile("/a.txt") == "hello world"

def test_ls_file():
    fs = FileSystem()
    fs.addContentToFile("/a.txt", "x")
    assert fs.ls("/a.txt") == ["a.txt"]

def test_nested_directories():
    fs = FileSystem()
    fs.mkdir("/a/b/c")
    assert fs.ls("/a/b") == ["c"]

def test_multiple_files():
    fs = FileSystem()
    fs.addContentToFile("/a.txt", "x")
    fs.addContentToFile("/b.txt", "y")
    result = fs.ls("/")
    assert sorted(result) == ["a.txt", "b.txt"]