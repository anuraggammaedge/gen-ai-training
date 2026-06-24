import os
from openai import (
    OpenAI,
    BadRequestError,
    APITimeoutError,
    RateLimitError,
    APIConnectionError
)
from dotenv import load_dotenv

load_dotenv()

GITHUB_KEY = os.getenv("GITHUB_KEY")


client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
    # timeout=0.01
)


def safe_chat(prompt):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[
                {"role": "system", "content":"You are a helpful assistant. give output in json format. {\"answer\":...}"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1024
            # max_tokens=1024000000000
        )
        return response.choices[0].message.content
    
    except BadRequestError as e:
        print(f"400 Bad Request Error: {e}")
        return "Invalid request."

    except APITimeoutError as e:
        print(f"API Timeout Error: {e}")
        return "Request timed out."
    
    except RateLimitError as e:
        print(f"Rate Limit Error: {e}")
        return "Rate limit exceeded. Please try again later."
    
    except APIConnectionError as e:
        print(f"API Connection Error: {e}")
        return "Failed to connect to the API. Please check your network connection."
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return "An unexpected error occurred. Please try again later."
    
safe_chat("Write a short poem about the beauty of nature.")