
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def generate_test_cases(requirement, context):

    system_prompt = f"""
You are a Senior QA Engineer AI.

Use similar past artifacts below as reference:
{context}

Generate structured test cases.

Output format:

Test Case ID:
Title:
Preconditions:
Steps:
Expected Result:
Priority:

Ensure:
- Positive cases
- Negative cases
- Boundary cases
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": requirement}
        ]
    )

    return response.choices[0].message.content


def generate_bdd(requirement, context):

    system_prompt = f"""
You are a QA automation expert.

Using reference:
{context}

Convert requirement to BDD format.

Format:

Feature:
Scenario:
Given:
When:
Then:
And:
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": requirement}
        ]
    )

    return response.choices[0].message.content
