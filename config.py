import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

if API_KEY:
    print("API key detected.")
else:
    print("No API key configured.")
    print("Live API requests are disabled.")