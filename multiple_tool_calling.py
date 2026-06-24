import os
from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

GITHUB_KEY = os.getenv("GITHUB_KEY")


client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
)

def get_weather(city):
    return {
        "city": city,
        "temperature": "30°C",
        "condition": "Sunny"
    }

def get_stock_price(symbol):
    return {
        "symbol": symbol,
        "price": "150.00",
    }
def get_current_time(city):
    return {
        "city": city,  
        "time": "12:00 PM",
    }

AVAILABLE_TOOLS = {
    "get_weather": get_weather,
    "get_stock_price": get_stock_price,
    "get_current_time": get_current_time
}

TOOLS = [
    {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string"}
            },
            "required": ["city"]
        }
    }
    },
    {
        "type": "function",
        "function": {
            "name": "get_stock_price",
            "description": "Get stock price",
            "parameters": {
                "type": "object",
                "properties": {
                    "symbol": {"type": "string"}
                },
                "required": ["symbol"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_current_time",
            "description": "Get current time in a city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string"}
                },
                "required": ["city"]
            }
        }
    }
]


def run_agent(user_prompt):

    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use the tools provided to answer user queries. Return the final answer in json format like {\"answer\": ...}. If you need to use a tool, call it with the appropriate arguments."},
        {"role": "user", "content": user_prompt}
    ]

    while True:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=TOOLS,
            temperature=0.7,
            max_tokens=1024
        )
        assistant_message = response.choices[0].message

        # Final answer
        if not assistant_message.tool_calls:
            return assistant_message.content

        messages.append(assistant_message)

        # Execute all tool calls
        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name

            function_args = json.loads(
                tool_call.function.arguments
            )

            function_to_call = AVAILABLE_TOOLS[
                function_name
            ]

            result = function_to_call(
                **function_args
            )

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                }
            )

answer = run_agent(
    "What is the weather in Pune, the stock price of AAPL, and current time in Mumbai?"
)

print(answer)