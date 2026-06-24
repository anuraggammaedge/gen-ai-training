import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

GITHUB_KEY = os.getenv("GITHUB_KEY")

github_client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
)