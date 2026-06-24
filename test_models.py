from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

models = [
    "openrouter/free",
    "openai/gpt-oss-20b:free",
    "openai/gpt-oss-120b:free",
    "google/gemma-4-31b-it:free",
    "meta-llama/llama-3.3-70b-instruct:free"
]

for model in models:
    try:
        print(f"\nTesting: {model}")

        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "user", "content": "Say hello"}
            ]
        )

        print("SUCCESS!")
        print(response.choices[0].message.content)
        break

    except Exception as e:
        print("FAILED:", e)
