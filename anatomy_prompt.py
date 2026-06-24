# Concepts:
# Role
# task
# context
# constraints
# output format


from client import github_client

SYSTEM_PROMPT = """
You are a senior financial Analyst.

Rules:
1. Focus on financial risks.
2. Maximum 5 bullet points.
3. Be concise.
"""

REPORT = """
Revenue increased 20%
Operating cost increased by 30%
profit margin decreased
"""

response = github_client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Task: Summarize report.\n\nReport:\n{REPORT}"},
    ],
)
print(response.choices[0].message.content)
