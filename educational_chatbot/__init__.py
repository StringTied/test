"""
Educational Chatbot Framework
A framework for uploading information and teaching subjects interactively
"""

__version__ = "1.0.0"
__author__ = "Educational Chatbot Team"

from .content_manager import ContentManager
from .chatbot_engine import EducationalChatbot

__all__ = ['ContentManager', 'EducationalChatbot']
