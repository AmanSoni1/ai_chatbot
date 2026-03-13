# import os
# import sys
# from langchain_groq import ChatGroq
# sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))


# def get_chatgroq_model():
#     """Initialize and return the Groq chat model"""
#     try:
#         # Initialize the Groq chat model with the API key
#         groq_model = ChatGroq(
#             api_key="",
#             model="",
#         )
#         return groq_model
#     except Exception as e:
#         raise RuntimeError(f"Failed to initialize Groq model: {str(e)}")

import os
from langchain_openai import ChatOpenAI
# from config.config import OPENAI_API_KEY

def get_openai_model():
    """Initialize and return OpenRouter model"""

    try:
        llm = ChatOpenAI(
            model="openai/gpt-4o-mini",   # OpenRouter model name
            # api_key=OPENAI_API_KEY,
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url="https://openrouter.ai/api/v1",
        )

        return llm

    except Exception as e:
        raise RuntimeError(f"Failed to initialize OpenRouter model: {str(e)}")