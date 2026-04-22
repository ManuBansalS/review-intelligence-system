import requests

try:
    print("Testing connectivity to google.com...")
    response = requests.get("https://www.google.com", timeout=10)
    print(f"Status Code: {response.status_code}")
except Exception as e:
    print(f"Google Failed: {e}")

try:
    print("\nTesting connectivity to github.com...")
    response = requests.get("https://www.github.com", timeout=10)
    print(f"Status Code: {response.status_code}")
except Exception as e:
    print(f"GitHub Failed: {e}")
