import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv() # Load variables from .env

api_key = os.getenv("GROQ_API_KEY")
print(f"Loaded Key: {api_key[:4]}... (hidden)")

try:
    client = Groq(api_key=api_key)
    chat_completion = client.chat.completions.create(
        messages=[{"role": "user", "content": "Say hello!"}],
        model="llama-3.3-70b-versatile",
    )
    print("Success! Response:", chat_completion.choices[0].message.content)
except Exception as e:
    print("Error:", e)