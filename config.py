import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Gemini API Configuration
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env. Please add it and retry.")

# Model Configuration
DEFAULT_MODEL = "gemini-2.5-flash"  # Default model (fall back to 'gemini-1.0-pro-vision-001' if 404)
BASE_URL = "https://api.google.com/v1"  # Placeholder; Gemini uses direct API key config

# Intent Classification Configuration
INTENTS = [
    "Refund",
    "Ad Booking",
    "Customer",
    "Agency",
    "Rajasthan Patrika",
    "Other"
]  # List of possible intents (single source of truth)

# Sample Queries for Testing
SAMPLE_QUERIES = [
    "How do I request a refund for my advertisement?",
    "Does Rajasthan Patrika have a mobile app?",
    "what is rp",
    "customer flow of rajasthan patrika"
]

# Output File Configuration
OUTPUT_FILE = "gemini_intent_results.json"