import openai
import re
import httpx
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()

class OpenaiClient:
    def simple_function():
        chat_completion = client.chat.completions.create(
            model = "gpt-3.5-turbo",
            messages = [{"role": "user", "content": "whats the sum of 9+9?"}]
        )

        response = chat_completion.choices[0].message.content
        return response

print(OpenaiClient.simple_function())

