"""Configuration module for the Intelligent Customer Support Agent."""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


def load_config():
    """Load environment variables from .env file."""
    load_dotenv('.env')
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        raise EnvironmentError('GOOGLE_API_KEY not found in .env file')
    return api_key


def initialize_llm(api_key: str = None, model: str = "gemini-2.5-flash"):
    """
    Initialize the language model.
    
    Args:
        api_key: Google API key. If None, will load from environment.
        model: Model name to use. Default is "gemini-2.5-flash".
    
    Returns:
        ChatGoogleGenerativeAI: Initialized language model instance.
    """
    if api_key is None:
        api_key = load_config()
    
    return ChatGoogleGenerativeAI(model=model, api_key=api_key)
