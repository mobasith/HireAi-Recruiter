import os
import time
from functools import wraps

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import google.generativeai as genai

from crewai import LLM

# Load environment variables
load_dotenv()

# Configuration
class Config:
    # Gemini API Configuration
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    
    # Email Configuration
    EMAIL_HOST = os.getenv("EMAIL_HOST", "smtp.gmail.com")
    EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
    EMAIL_USER = os.getenv("EMAIL_USER")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
    
    # CrewAI Configuration for Gemini
    # LLM_MODEL = "gemini/gemini-2.0-flash"
    # TEMPERATURE = 0.7

    # llm = LLM(
    # model="gemini/gemini-2.0-flash",
    # temperature=0.7,
    #)


# Configure Gemini
if Config.GEMINI_API_KEY:
    genai.configure(api_key=Config.GEMINI_API_KEY)

# Rate limiting decorator for API calls
def rate_limit_handler(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if "quota" in str(e).lower() or "rate" in str(e).lower():
                print("⚠️ Rate limit reached. Waiting 60 seconds...")
                time.sleep(60)
                return func(*args, **kwargs)
            else:
                raise e
    return wrapper

# Gemini LLM instance
# def get_gemini_llm():
#     return ChatGoogleGenerativeAI(
#         model=Config.llm.model,
#         temperature=Config.llm.temperature,
#         google_api_key=Config.GEMINI_API_KEY
#     )

# Gemini LLM instance - FIXED VERSION
def get_gemini_llm():
    """Create a properly configured Gemini LLM for CrewAI"""
    return LLM(
        model="gemini/gemini-2.0-flash",
        api_key=Config.GEMINI_API_KEY,
        temperature=0.7
    )



