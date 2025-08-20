"""
Advanced models for keyword extraction from resumes and job descriptions.
This module contains more sophisticated approaches beyond simple keyword matching.
"""
import spacy
from collections import Counter

class KeywordModel:
    def __init__(self, nlp=None):
        """Initialize with a spaCy model."""
        self.nlp = nlp or spacy.load("en_core_web_sm")
    
    def extract_noun_phrases(self, text, min_len=2, max_len=5):
        """
        Extract noun phrases (multi-word expressions) that are likely to be skills or technologies.
        Filters out phrases that are too short or too long, and those that are mostly stopwords.
        """
        doc = self.nlp(text)
        noun_phrases = []
        for chunk in doc.noun_chunks:
            phrase = chunk.text.strip().lower()
            # Filter by length and stopword ratio
            words = [t for t in chunk if not t.is_punct]
            if min_len <= len(words) <= max_len:
                stopword_ratio = sum(1 for t in words if t.is_stop) / len(words)
                if stopword_ratio < 0.5:
                    noun_phrases.append(phrase)
        return list(set(noun_phrases))
    
    def extract_entities(self, text):
        """Extract named entities which might be technologies or certifications."""
        doc = self.nlp(text)
        entities = [ent.text.lower() for ent in doc.ents]
        return entities
    
    def extract_frequent_terms(self, text, min_count=2):
        """Extract frequently occurring terms."""
        doc = self.nlp(text)
        words = [token.text.lower() for token in doc 
                if not token.is_stop and not token.is_punct and token.is_alpha]
        
        # Count word frequencies
        word_freq = Counter(words)
        
        # Return words that appear more than min_count times
        return [word for word, count in word_freq.items() if count >= min_count]
    
    def extract_with_context(self, text, context_words=["experience", "skill", "proficient", "knowledge", "expertise", "familiar", "background"]):
        """
        Extract words and phrases that appear near context words that suggest skills.
        E.g., "Experienced in Python and JavaScript" would extract "Python", "JavaScript".
        """
        doc = self.nlp(text)
        context_skills = set()
        for sent in doc.sents:
            sent_lower = sent.text.lower()
            if any(cw in sent_lower for cw in context_words):
                # Extract noun phrases and entities in this sentence
                for chunk in sent.noun_chunks:
                    phrase = chunk.text.strip().lower()
                    if len(phrase.split()) <= 5:
                        context_skills.add(phrase)
                for ent in sent.ents:
                    if ent.label_ in {"ORG", "PRODUCT", "SKILL", "LANGUAGE"}:
                        context_skills.add(ent.text.strip().lower())
        return list(context_skills)


# Example usage:
# model = KeywordModel()
# text = "Experienced in Python and JavaScript with 5 years of project management. Strong background in data analysis and cloud computing."
# print("Noun phrases:", model.extract_noun_phrases(text))
# print("Entities:", model.extract_entities(text))
# print("Frequent terms:", model.extract_frequent_terms(text))
# print("Contextual skills:", model.extract_with_context(text))
