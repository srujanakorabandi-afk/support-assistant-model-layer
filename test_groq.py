from app.providers.groq_provider import GroqProvider

provider = GroqProvider()

response = provider.generate(
    "Explain Python in one sentence."
)

print(response)
