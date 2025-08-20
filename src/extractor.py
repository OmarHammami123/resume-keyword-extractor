import spacy
import json
import os
from pathlib import Path
from models.keyword_model import KeywordModel
from utils.text_processor import clean_text, expand_abbreviations_for_extraction

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")
# Create KeywordModel instance
keyword_model = KeywordModel(nlp)

def load_skills_dictionary():
    """Load skills dictionary from JSON file."""
    skills_path = Path(__file__).parent / "data" / "skills_dictionary.json"
    with open(skills_path, "r", encoding="utf-8") as file:
        skills_data = json.load(file)
        skills_list = set(skills_data.keys())
    return skills_list    



def extract_keywords(text, skills_list):
    """
    Extract skills from text using a provided skills list and advanced NLP techniques.
    Returns a list of matched skills.
    """
    # Clean and preprocess the text
    clean_text_content = clean_text(text)
    processed_text = expand_abbreviations_for_extraction(clean_text_content)
    # Remove stopwords for better matching
    from utils.text_processor import remove_stopwords
    processed_text = remove_stopwords(processed_text)

    # Basic keyword matching
    doc = nlp(processed_text)
    found_skills = set()

    # Single token matching
    for token in doc:
        token_text = token.text.lower()
        if token_text in skills_list:
            found_skills.add(token_text)

    # Advanced extraction for multi-word skills
    noun_phrases = keyword_model.extract_noun_phrases(text)
    for phrase in noun_phrases:
        if phrase in skills_list:
            found_skills.add(phrase)

    # Extract skills based on contextual clues
    context_skills = keyword_model.extract_with_context(text)
    for skill in context_skills:
        if skill in skills_list:
            found_skills.add(skill)

    return list(found_skills)

def calculate_fit_score(resume_skills, job_skills):
    """
    Calculate a fit score between resume skills and job description skills.
    Returns a percentage score and matching skills.
    """
    if not job_skills:
        return 0, []
    
    matching_skills = [skill for skill in resume_skills if skill in job_skills]
    score = (len(matching_skills) / len(job_skills)) * 100
    return round(score, 2), matching_skills
