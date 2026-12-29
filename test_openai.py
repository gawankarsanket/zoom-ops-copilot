
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("Connecting to OpenAI...")

try:
    models = client.models.list()

    print("\nAvailable GPT models:\n")

    for model in models.data:
        if "gpt" in model.id.lower():
            print(model.id)

    print("\nOpenAI connection successful!")

except Exception as e:
    print(f"\nOpenAI connection failed: {e}")
