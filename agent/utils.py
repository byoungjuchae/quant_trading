from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()


def load_llm():
    llm = ChatOpenAI(
    model="qwen/qwen3.6-flash",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

    return llm