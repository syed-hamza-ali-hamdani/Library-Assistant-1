"""
Configuration settings for the Library Assistant
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is required in environment variables")
    
    MODEL_NAME = os.getenv("MODEL_NAME", "gemini-1.5-flash")
    TEST_MEMBER_ID = os.getenv("TEST_MEMBER_ID", "M-9999")