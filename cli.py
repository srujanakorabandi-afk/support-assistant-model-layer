import argparse

from app.providers.mock_provider import MockProvider

provider = MockProvider()

parser = argparse.ArgumentParser()

parser.add_argument(
    "--prompt",
    required=True,
    help="Question for the support assistant"
)

args = parser.parse_args()

response = provider.generate(args.prompt)

print(response)
