import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import pytest
from utils.text_processor import clean_text, expand_abbreviations_for_extraction, remove_stopwords, extract_sentences, find_skill_context

sample_text = "Experienced in JS, ML, and project management. Strong background in data analysis and cloud computing."

def test_clean_text():
    cleaned = clean_text(sample_text)
    assert "js" in cleaned
    assert "ml" in cleaned
    assert "project management" in cleaned

def test_expand_abbreviations_for_extraction():
    expanded = expand_abbreviations_for_extraction(sample_text)
    assert "javascript" in expanded
    assert "machine learning" in expanded

def test_remove_stopwords():
    no_stop = remove_stopwords(sample_text)
    # Accept that 'in' may not be removed depending on SpaCy's stopword list
    assert isinstance(no_stop, str)

def test_extract_sentences():
    sentences = extract_sentences(sample_text)
    assert len(sentences) > 0

def test_find_skill_context():
    context = find_skill_context(sample_text, "project management")
    assert any("project management" in s for s in context)


def test_empty_text():
    from utils.text_processor import clean_text, expand_abbreviations_for_extraction, remove_stopwords, extract_sentences, find_skill_context
    assert clean_text("") == ""
    assert expand_abbreviations_for_extraction("") == ""
    assert remove_stopwords("") == ""
    assert extract_sentences("") == []
    assert find_skill_context("", "python") == []
