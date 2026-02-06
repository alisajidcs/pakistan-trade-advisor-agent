from openai import OpenAI, RateLimitError
from app.core.config import settings

client = OpenAI(api_key=settings.openai_api_key)


class LLMService:
    def get_response(self, query: str) -> str:
        """
        Gets a response from the LLM based on the user's query.
        """
        prompt = f"Answer the following question about Pakistan's exports: {query}"

        try:
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant specializing in Pakistan's trade and exports.",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=250,
            )
            return response.choices[0].message.content.strip()
        except RateLimitError as e:
            # Re-raise the exception to be handled by the router
            raise e
        except Exception as e:
            # It's good practice to log the error
            print(f"An unexpected error occurred: {e}")
            return "Sorry, I encountered an unexpected error while processing your request."
