from groq import Groq, APIStatusError
from app.core.config import settings

# Initialize client
groq_client = Groq(api_key=settings.groq_api_key)

GROQ_MODEL = "openai/gpt-oss-120b"


class LLMService:
    def get_response(self, query: str) -> str:
        """
        Gets a response from the Groq LLM based on the user's query.
        """
        return self._get_groq_response(query)

    def _get_groq_response(self, query: str) -> str:
        prompt = f"Answer the following question about Pakistan's exports: {query}"
        try:
            response = groq_client.chat.completions.create(
                model=GROQ_MODEL,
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
        except APIStatusError as e:
            if e.status_code == 404:
                # Extract the specific error message and status code from the response
                error_details = e.response.json()
                error_message = error_details.get("error", {}).get(
                    "message", "Unknown error"
                )
                status_code = e.status_code
                raise Exception(
                    f"Groq API Error: {error_message} (Status: {status_code})"
                )
            raise e
        except Exception as e:
            # Groq's API might have different exception types, but a general catch is safe for now
            print(f"An unexpected Groq error occurred: {e}")
            raise Exception("An unexpected error occurred with the Groq service.")
