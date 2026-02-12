import jwt
import time
import requests
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_APP_ID = os.getenv("GITHUB_APP_ID")
INSTALLATION_ID = os.getenv("GITHUB_INSTALLATION_ID")
PRIVATE_KEY_PATH = os.getenv("PRIVATE_KEY_PATH")


def generate_jwt():
    with open(PRIVATE_KEY_PATH, "r") as f:
        private_key = f.read()

    payload = {
        "iat": int(time.time()),
        "exp": int(time.time()) + 300,  # 5 minutes expiration
        "iss": int(GITHUB_APP_ID)  # Convert to int
    }

    return jwt.encode(payload, private_key, algorithm="RS256")


def get_installation_token():
    jwt_token = generate_jwt()

    headers = {
        "Authorization": f"Bearer {jwt_token}",
        "Accept": "application/vnd.github+json"
    }
    
    url = f"https://git.viasat.com/api/v3/app/installations/{INSTALLATION_ID}/access_tokens"
    print(f"DEBUG: URL={url}")
    print(f"DEBUG: APP_ID={GITHUB_APP_ID}, INSTALLATION_ID={INSTALLATION_ID}")

    response = requests.post(url, headers=headers)
    
    print(f"DEBUG: Response Status={response.status_code}")
    print(f"DEBUG: Response Body={response.text}")

    response.raise_for_status()

    return response.json()["token"]
