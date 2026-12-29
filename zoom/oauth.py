
import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN_URL = "https://zoom.us/oauth/token"


def get_access_token():
    """Generate a Zoom Server-to-Server OAuth access token."""

    account_id = os.getenv("ZOOM_ACCOUNT_ID")
    client_id = os.getenv("ZOOM_CLIENT_ID")
    client_secret = os.getenv("ZOOM_CLIENT_SECRET")

    if not all([account_id, client_id, client_secret]):
        raise ValueError(
            "Missing Zoom credentials. Check your .env file."
        )

    response = requests.post(
        TOKEN_URL,
        auth=(client_id, client_secret),
        data={
            "grant_type": "account_credentials",
            "account_id": account_id,
        },
        timeout=30,
    )

    if not response.ok:
        raise RuntimeError(
            f"Zoom token generation failed: "
            f"HTTP {response.status_code} - {response.text}"
        )

    token_data = response.json()
    access_token = token_data.get("access_token")

    if not access_token:
        raise RuntimeError(
            "Access token missing from Zoom response."
        )

    return access_token


if __name__ == "__main__":
    token = get_access_token()
    print("Access token generated successfully.")
    print(f"Token length: {len(token)}")
