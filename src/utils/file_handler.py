"""
Utilities for handling file operations in the Resume Keyword Extractor.
This module provides functions for reading different file formats.
"""
import PyPDF2
import io
import os
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)



def read_pdf(file_obj):
    """
    Extract text from a PDF file.
    
    Args:
        file_obj: A file-like object containing PDF data
        
    Returns:
        str: The extracted text from the PDF
    """
    try:
        pdf_reader = PyPDF2.PdfReader(file_obj)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text
    except Exception as e:
        logger.error(f"Error reading PDF file: {e}")
        return ""
    
    
    
def read_text(file_obj):
    """
    Read content from a text file.
    
    Args:
        file_obj: A file-like object containing text data
        
    Returns:
        str: The content of the text file
    """
    try:
        return file_obj.getvalue().decode("utf-8", errors="ignore")
    except Exception as e:
        logger.error(f"Error reading text file: {e}")
        return ""
    


def detect_file_type(file_obj):
    """
    Detect the type of a file based on extension or content.
    
    Args:
        file_obj: A file object with a name attribute
        
    Returns:
        str: The detected file type ("pdf", "text", or "unknown")
    """
    if hasattr(file_obj, 'name'):
        if file_obj.name.lower().endswith('.pdf'):
            return 'pdf'
        elif file_obj.name.lower().endswith(('.txt', '.text')):
            return 'text'
    return 'unknown'



def extract_text(file):
    """Extract text from a file based on its type.
    
    Args:
        file: The file object to extract text from.
        
    Returns:
        str: The extracted text.
    """
    if file is None:
        return ""
    
    file_type = detect_file_type(file)
    if file_type == 'pdf':
        return read_pdf(file)
    elif file_type == 'text':
        return read_text(file)
    else:
        logger.warning("Unsupported file type. Please upload a PDF or text file.")
        return ""
    
    
def save_upload_file(uploaded_file, save_path="./uploads"):
    """Save the uploaded file to a specified path.
    
    Args:
        uploaded_file: The file object to save.
        save_path (str): The directory where the file will be saved.
        
    Returns:
        str: The path to the saved file.
    """
    try:
        Path(save_path).mkdir(parents=True, exist_ok=True)
        
        file_path = os.path.join(save_path, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        return file_path
    except Exception as e:
        logger.error(f"Error saving file: {e}")
        return None    
        
