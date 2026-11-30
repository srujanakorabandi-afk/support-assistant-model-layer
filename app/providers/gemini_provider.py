import os
from dotenv import load_dotenv
from google import genai

from .base import LLMProvider

load_dotenv()


class GeminiProvider(LLMProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def generate(self, prompt: str):

        response = self.client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        return {
            "provider": "gemini",
            "text": response.text
        }
