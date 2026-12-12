import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Find the project folder
current_file = Path(__file__)
project_folder = current_file.parent.parent

# Load the API key from .env
load_dotenv(project_folder / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Send a test question to Gemini
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explain what SQL is in simple words."
)

# Display Gemini's answer
print("\nGEMINI RESPONSE:")
print(response.text)
