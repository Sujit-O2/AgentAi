import os

import dotenv
import requests

dotenv.load_dotenv()

API_KEY = os.environ["LAPI_KEY"]
url = "https://api.groq.com/openai/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
while True:
    text= input("\n\nASK: ").split()  
    payload = {
    "model": "moonshotai/kimi-k2-instruct",
    "messages": [
        {"role": "user", "content":f"you are an agen t that is going to help the users   ....   +{text}"}
    ],
    
    }



    response = requests.post(url, headers=headers, json=payload)

    data = response.json()

    reply = data["choices"][0]["message"]["content"]

    print("\n\nGroq says:", reply)
