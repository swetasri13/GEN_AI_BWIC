"""
Configuration for BWIC Agent
"""

import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = 'sk-abcdef1234567890abcdef1234567890abcdef12' #os.getenv("OPENAI_API_KEY")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-3.5-turbo")  # or "gpt-4o-mini""gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"

# Analysis Parameters
DEFAULT_TEMPERATURE = 0.3  # Lower for more consistent analytical output
MAX_TOKENS = 2000  # Adjust based on model limits

# Output Formatting
TABLE_WIDTH = 80
MAX_BID_SCENARIOS = 5

