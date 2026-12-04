
import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test question
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an HR policy is in two simple sentences."
)

# Print Gemini's answer
print("\nGEMINI RESPONSE:\n")
print(response.text)
