import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

GITHUB_KEY = os.getenv("GITHUB_KEY")


get_weather = lambda city: {"city": city, "temperature": "30°C", "condition": "Sunny"}

client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
)

tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"],
        },
    },
}]

messages = [{"role": "user", "content": "What's the weather in Pune?"}]
resp = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
msg = resp.choices[0].message

if msg.tool_calls:
    call = msg.tool_calls[0]
    args = json.loads(call.function.arguments) 
    result = get_weather(args["city"])

    messages.append(msg)
    messages.append({
        "role": "tool",
        "tool_call_id": call.id,
        "content": json.dumps(result),
    })
    final = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)
    print(final.choices[0].message.content) 