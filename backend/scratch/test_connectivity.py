import os
import httpx
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key starts with: {api_key[:10]}...")

try:
    print("Testing connectivity to api.openai.com (Forcing HTTP/1.1)...")
    # Force HTTP/1.1 by disabling http2
    with httpx.Client(http1=True, http2=False, timeout=10) as client:
        response = client.get("https://api.openai.com/v1/models", headers={"Authorization": f"Bearer {api_key}"})
        print(f"Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Success! Connection with HTTP/1.1 is working.")
        else:
            print(f"Error: {response.text}")
except Exception as e:
    print(f"HTTP/1.1 Failed: {e}")

try:
    print("\nTesting connectivity to api.openai.com (Standard Client)...")
    with httpx.Client(timeout=10) as client:
        response = client.get("https://api.openai.com/v1/models", headers={"Authorization": f"Bearer {api_key}"})
        print(f"Status Code: {response.status_code}")
except Exception as e:
    print(f"Standard Client Failed: {e}")
