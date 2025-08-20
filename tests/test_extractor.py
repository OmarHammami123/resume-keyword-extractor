import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import pytest
from extractor import extract_keywords, calculate_fit_score, load_skills_dictionary

sample_resume = "Experienced in Python, JavaScript, and project management. Strong background in data analysis and cloud computing."
sample_job = "Looking for skills in Python, JavaScript, data analysis, cloud computing, and leadership."
skills = load_skills_dictionary()


def test_extract_keywords():
    resume_skills = extract_keywords(sample_resume, skills)
    job_skills = extract_keywords(sample_job, skills)
    assert "python" in resume_skills
    assert "javascript" in resume_skills
    assert "data analysis" in resume_skills
    assert "cloud computing" in resume_skills
    assert "project management" in resume_skills
    assert "leadership" in job_skills


def test_calculate_fit_score():
    resume_skills = extract_keywords(sample_resume, skills)
    job_skills = extract_keywords(sample_job, skills)
    score, matching_skills = calculate_fit_score(resume_skills, job_skills)
    assert score > 0
    assert "python" in matching_skills
    assert "javascript" in matching_skills
    assert "data analysis" in matching_skills
    assert "cloud computing" in matching_skills


def test_empty_resume():
    resume_skills = extract_keywords("", skills)
    assert resume_skills == []

def test_empty_job():
    job_skills = extract_keywords("", skills)
    assert job_skills == []

def test_unsupported_file_type():
    from utils.file_handler import detect_file_type
    class DummyFile:
        def __init__(self, name):
            self.name = name
    file = DummyFile("resume.docx")
    assert detect_file_type(file) == "unknown"
