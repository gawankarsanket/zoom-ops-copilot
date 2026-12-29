
import requests


from .oauth import get_access_token

BASE_URL = "https://api.zoom.us/v2"


def zoom_api_call(
    method,
    endpoint,
    params=None,
    json_data=None,
):
    """Make an authenticated request to the Zoom REST API."""

    access_token = get_access_token()

    url = f"{BASE_URL}/{endpoint.lstrip('/')}"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
    }

    response = requests.request(
        method=method.upper(),
        url=url,
        headers=headers,
        params=params,
        json=json_data,
        timeout=60,
    )

    if not response.ok:
        raise RuntimeError(
            f"Zoom API request failed: "
            f"{method.upper()} {endpoint} | "
            f"HTTP {response.status_code} | "
            f"{response.text}"
        )

    if response.status_code == 204 or not response.content:
        return None

    return response.json()
