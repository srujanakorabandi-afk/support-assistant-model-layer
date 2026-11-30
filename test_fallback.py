from app.providers.groq_provider import GroqProvider
from app.providers.mock_provider import MockProvider
from app.routing.fallback import FallbackClient

client = FallbackClient(
    [
        GroqProvider(),
        MockProvider()
    ]
)

response = client.generate(
    "What is Python?"
)

print(response)
