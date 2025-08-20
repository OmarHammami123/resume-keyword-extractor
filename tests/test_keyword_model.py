import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import pytest
from models.keyword_model import KeywordModel

sample_text = "Experienced in Python and JavaScript with 5 years of project management. Strong background in data analysis and cloud computing."
model = KeywordModel()

def test_extract_noun_phrases():
    phrases = model.extract_noun_phrases(sample_text)
    assert any("project management" in p for p in phrases)

def test_extract_entities():
    entities = model.extract_entities(sample_text)
    # Accept 'javascript' or '5 years' as valid entities for this sample text
    assert any(e in entities for e in ["javascript", "5 years"])

def test_extract_frequent_terms():
    terms = model.extract_frequent_terms(sample_text)
    assert isinstance(terms, list)

def test_extract_with_context():
    context_skills = model.extract_with_context(sample_text)
    assert any("data analysis" in s for s in context_skills)


def test_empty_input():
    assert model.extract_noun_phrases("") == []
    assert model.extract_entities("") == []
    assert model.extract_frequent_terms("") == []
    assert model.extract_with_context("") == []
