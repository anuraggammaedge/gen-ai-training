from client import github_client

FEW_SHOT_PROMPT = """
Classify sentiment.
  
Review: Amazing product
Sentiment: Positive

Review: Terrible support
Sentiment: Negative

Review: It works fine
Sentiment: Neutral

Review: Best value for money
Sentiment:Positive

"""
prompt = """Review: The battery dies in 2 hours but the screen looks great.
Review: Exactly what I needed if my goal was to waste fifty dollars.
Review: Can you tell me what time the store closes tomorrow?
"""

response = github_client.chat.completions.create(
    model="gpt-4o-mini",
    temperature=0.0,
    max_tokens=1024,
    # response_format={
    #     "type":"json_object"
    # },
    messages=[{"role": "system", "content": FEW_SHOT_PROMPT}, {"role": "user", "content":prompt}],
)

print(response.choices[0].message.content)
