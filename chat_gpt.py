import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# gpt_client = OpenAI() 

GITHUB_KEY = os.getenv("GITHUB_KEY")

github_client = OpenAI(
    api_key=GITHUB_KEY,
    base_url="https://models.github.ai/inference",
)

def get_gpt_response(prompt):
    response = github_client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content":"You are a helpful assistant. give output in json format. {\"answer\":...}"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=1024
    )
    return response

# response = get_gpt_response("Write a short poem about the beauty of nature.")

# print(response.choices[0].message.content)
# print(response.usage)
# print(response.choices[0].finish_reason)
# print(response.output_text)



# messages History
def multi_loop_chat():
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant."
        }
    ]

    while True:
        prompt: str = input("User: ")
        if prompt.lower() == "exit":
            break
        messages.append({"role": "user", "content": prompt})

        response = github_client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=messages,
            temperature=0.7,
            max_tokens=1024
        )

        assistant_message = response.choices[0].message

        print(f"Assistant: {assistant_message.content}")
        print("\nUsage:", response.usage)

        messages.append({"role": "assistant", "content": assistant_message.content})

        INPUT_PRICE = 0.15
        OUTPUT_PRICE = 0.60

        usage = response.usage

        cost = (
            usage.prompt_tokens * INPUT_PRICE +
            usage.completion_tokens * OUTPUT_PRICE
        ) / 1_000_000

        print(f"Cost: ${cost:.8f}")
        print(f"Cost (INR): ₹{cost * 83:.6f}")

# multi_loop_chat()


# Streaming response
def streaming_chat():
    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Write a short poem about the beauty of nature."
        }
    ]

    response = github_client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=1024,
        stream=True
    )

    for chunk in response:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
            print(chunk.choices[0].delta.content, end="", flush=True)

# streaming_chat()