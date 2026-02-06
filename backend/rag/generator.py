import os
from groq import Groq
from backend.core.config import settings
from backend.core.prompt import SYSTEM_PROMPT

class Generator:
    def __init__(self):
        if not settings.GROQ_API_KEY:
            raise ValueError("GROQ_API_KEY is not set in environment variables.")
            
        self.client = Groq(api_key=settings.GROQ_API_KEY)

    def generate_answer(self, query: str, context: str) -> str:
        """
        Sends the query and context to Groq API.
        """
        if not context:
            # Short circuit if no docs found, per rules
            return "I don't have that information in the company knowledge base."

        formatted_prompt = SYSTEM_PROMPT.format(
            context=context,
            question=query
        )

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": formatted_prompt,
                    }
                ],
                model=settings.GROQ_MODEL,
                temperature=0.1, # Low temp for factual answers
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            print(f"Error contacting Groq API: {e}")
            return "An error occurred while generating the answer."