"""
Text processing utilities for the Resume Keyword Extractor.
This module provides functions for cleaning and processing text data.
"""
import re
import spacy
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load spaCy model
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    logger.error("SpaCy model not found. Make sure to download it with: python -m spacy download en_core_web_sm")
    raise

def clean_text(text):
    """
    Clean text by removing special characters and normalizing whitespace.
    
    Args:
        text (str): The input text to clean
        
    Returns:
        str: Cleaned text
    """
    if not text:
        return ""
        
    # Convert to lowercase
    text = text.lower()
    
    # Replace multiple newlines with single space
    text = re.sub(r'\n+', ' ', text)
    
    # Replace multiple spaces with single space
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters but keep alphanumeric and spaces
    text = re.sub(r'[^\w\s]', '', text)
    
    return text.strip()

def expand_abbreviations_for_extraction(text):
    """
    Preprocess text specifically for keyword extraction by expanding abbreviations and normalizing text for better matching.
    
    Args:
        text (str): The input text
        
    Returns:
        str: Preprocessed text
    """
    # First clean the text
    cleaned_text = clean_text(text)
    
    # Expand abbreviations and common shortcuts
    abbreviations = {
        'js': 'javascript',
        'ts': 'typescript',
        'py': 'python',
        'ai': 'artificial intelligence',
        'ml': 'machine learning',
        'dl': 'deep learning',
        'nlp': 'natural language processing',
        'cv': 'computer vision',
        'ui': 'user interface',
        'ux': 'user experience',
        'aws': 'amazon web services',
        'gcp': 'google cloud platform',
        'db': 'database',
        'dbs': 'databases',
        'algo': 'algorithm',
        'algos': 'algorithms',
        'api': 'application programming interface',
        'apis': 'application programming interfaces',
        'oop': 'object oriented programming',
        'fp': 'functional programming'
    }
    
    for abbr, full in abbreviations.items():
        # Replace full word boundaries
        cleaned_text = re.sub(r'\b' + abbr + r'\b', full, cleaned_text)
    
    return cleaned_text

def tokenize_text(text):
    """
    Tokenize text using spaCy.
    
    Args:
        text (str): The input text to tokenize
        
    Returns:
        list: List of tokens
    """
    doc = nlp(text)
    return [token.text for token in doc]

def remove_stopwords(text):
    """
    Remove common stopwords from text.
    
    Args:
        text (str): The input text
        
    Returns:
        str: Text with stopwords removed
    """
    doc = nlp(text)
    filtered_tokens = [token.text for token in doc if not token.is_stop]
    return " ".join(filtered_tokens)

def extract_sentences(text):
    """
    Extract sentences from text using spaCy.
    
    Args:
        text (str): The input text
        
    Returns:
        list: List of sentences
    """
    doc = nlp(text)
    return [sent.text for sent in doc.sents]

def find_skill_context(text, skill):
    """
    Find sentences containing a specific skill for context.
    
    Args:
        text (str): The input text
        skill (str): The skill to search for
        
    Returns:
        list: List of sentences containing the skill
    """
    sentences = extract_sentences(text)
    skill_lower = skill.lower()
    matching_sentences = [s for s in sentences if skill_lower in s.lower()]
    return matching_sentences

