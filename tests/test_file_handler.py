import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import pytest
from utils.file_handler import detect_file_type

class DummyFile:
    def __init__(self, name):
        self.name = name
        self._value = b"Sample text"
    def getvalue(self):
        return self._value

def test_detect_file_type_pdf():
    file = DummyFile("resume.pdf")
    assert detect_file_type(file) == "pdf"

def test_detect_file_type_txt():
    file = DummyFile("resume.txt")
    assert detect_file_type(file) == "text"

def test_detect_file_type_unknown():
    file = DummyFile("resume.docx")
    assert detect_file_type(file) == "unknown"


def test_empty_file():
    from utils.file_handler import extract_text
    assert extract_text(None) == ""
