import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key starts with: {api_key[:10]}...")

try:
    print("Testing connectivity to api.openai.com using requests...")
    response = requests.get("https://api.openai.com/v1/models", headers={"Authorization": f"Bearer {api_key}"}, timeout=10)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        print("Success! Connection using requests is working.")
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Requests Failed: {e}")
