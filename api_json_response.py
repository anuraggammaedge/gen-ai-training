import os
from pydantic import BaseModel
from typing import Literal
from openai import OpenAI
from dotenv import load_dotenv


class SupportTicket(BaseModel):
    category: Literal["Billing", "Technical", "Account", "General"]

    urgency: Literal["Low", "Medium", "High", "Citical"]

    summary: str


load_dotenv()

GITHUB_KEY = os.getenv("GITHUB_KEY")

client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
)

def classify_ticket(message):
    try:
        response = client.chat.completions.parse(
            model="openai/gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": """
                Extract:
                - category
                - urgency
                - summary

                Return only valid structured data.
                """,
                },
                {"role": "user", "content": message},
            ],
            temperature=0.7,
            max_tokens=1024,
            response_format=SupportTicket,
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return

ticket = classify_ticket(
    """
    hey idk whats going on lol 

    bank account deleted

    app weird

    clicked upgrade maybe twice???

    bank msg came 2 times

    help
    """
)

print(ticket)