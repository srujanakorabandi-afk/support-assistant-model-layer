class FallbackClient:

    def __init__(self, providers):
        self.providers = providers

    def generate(self, prompt):

        last_error = None

        for provider in self.providers:

            try:
                return provider.generate(prompt)

            except Exception as e:

                print(
                    f"Provider failed: {type(provider).__name__}"
                )

                last_error = e

        raise last_error
