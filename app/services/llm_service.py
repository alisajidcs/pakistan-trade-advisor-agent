import json
from groq import Groq
from app.core.config import settings

# Initialize client
groq_client = Groq(api_key=settings.groq_api_key)

GROQ_MODEL = "openai/gpt-oss-120b"


class LLMService:
    def get_response_stream(self, query: str):
        """
        Gets a streaming response from the Groq LLM.
        """
        return self._get_groq_response_stream(query)

    def _get_groq_response_stream(self, query: str):
        prompt = f"Answer the following question about Pakistan's exports: {query}"
        try:
            yield f"data: {json.dumps({'status': 'thinking'})}\n\n"

            stream = groq_client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful assistant specializing in Pakistan's trade and exports. And you keep you answers concise and to the point.",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=2048,
                stream=True,
            )
            for chunk in stream:
                content = chunk.choices[0].delta.content or ""
                if content:
                    yield f"data: {json.dumps({'status': 'in_progress', 'content': content})}\n\n"

            yield f"data: {json.dumps({'status': 'done'})}\n\n"

        except Exception as e:
            print(f"An error occurred while streaming: {e}")
            yield f"data: {json.dumps({'status': 'error', 'content': str(e)})}\n\n"
