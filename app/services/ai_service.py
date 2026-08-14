import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_ai(messages: list):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    return response.choices[0].message.content

def generate_title(content: str):
    response = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages = [
            {
                "role": "system",
                "content": (
                    "Generate a short title for this conversation. "
                    "The title must be 3 to 6 words. "
                    "Output ONLY the title. "
                    "Do not explain your answer. "
                    "Do not use quotation marks. "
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