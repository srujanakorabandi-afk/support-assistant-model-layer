from app.providers.gemini_provider import GeminiProvider

provider = GeminiProvider()

response = provider.generate(
    "Explain Python in one sentence."
)

print(response)
