from .base import LLMProvider


class MockProvider(LLMProvider):

    def generate(self, prompt: str):
        return {
            "provider": "mock",
            "text": f"Answer for: {prompt}"
        }
