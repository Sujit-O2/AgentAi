import requests
import json
import dotenv
import os

dotenv.load_dotenv()

API_KEY =os.environ("G_API_KEY")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

payload = {
    "contents": [
        {
            "parts": [
                {"text": "Hello, how are you?"}
            ]
        }
    ]
}

headers = {
    "Content-Type": "application/json"
}

response = requests.post(URL, headers=headers, data=json.dumps(payload))

data = response.json()

# Extract the model reply
reply = data["candidates"][0]["content"]["parts"][0]["text"]

print("Gemini says:", reply)
