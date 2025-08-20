"""
This file makes the directory a Python package, allowing imports from this module.
"""
# Import key components to make them available at the package level
from .keyword_model import KeywordModel

__all__ = ['KeywordModel']