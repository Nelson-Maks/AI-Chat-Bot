import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_ai(messages: list):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    return response.choices[0].message.content

def stream_ai(messages: list):
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        stream=True
    )

    for chunk in response:
        content = chunk.choices[0].delta.content

        if content:
            yield content

def generate_title(content: str):
    response = client.chat.completions.create(
        model = "openai/gpt-oss-120b",
        messages = [
            {
                "role": "system",
                "content": (
                    "Generate a short title for this conversation."
                    "The title must be 3 to 6 words."
                    "Output ONLY the title."
                    "Do not explain your answer."
                    "Do not use quotation marks."
                    "Do not write a sentence."
                )
            },
            {
                "role": "user",
                "content": content
            }
        ]
    )
    return response.choices[0].message.content.strip()