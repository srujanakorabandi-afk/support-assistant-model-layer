from app.providers.mock_provider import MockProvider


provider = MockProvider()

response = provider.generate(
    "How do I reset my password?"
)

print(response)

