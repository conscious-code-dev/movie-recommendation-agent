# src/cinegraph/config.py
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os

# load .env values
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(
    openai_api_key=OPENAI_API_KEY,
    model_name="gpt-4",
    temperature=0.7,
    max_tokens=250
)
if not OPENAI_API_KEY:
    raise ValueError("Missing OPENAI_API_KEY in environment!")
