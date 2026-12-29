
from zoom.zoom_api import zoom_api_call

import os
from dotenv import load_dotenv

load_dotenv()


#Read total user licenses from environment variable
TOTAL_USER_LICENSES = int(os.getenv("TOTAL_USER_LICENSES", "2627"))




def get_zoom_user_summary():
    """
    Retrieve account-level user statistics from Zoom.

    Returns:
        dict: Zoom user summary metrics.
    """

    data = zoom_api_call("GET", "/users/summary")

    if not isinstance(data, dict):
        raise RuntimeError("Unexpected response from Zoom API.")

    required_fields = [
        "licensed_users_count",
        "basic_users_count",
        "on_prem_users_count",
        "room_users_count",
        "pending_users_count",
        "join_only_users_count",
        "total_users_count",
    ]

    missing = [
        field for field in required_fields
        if field not in data
    ]

    if missing:
        raise RuntimeError(
            f"Zoom response is missing fields: {missing}"
        )

    return {
        field: data[field]
        for field in required_fields
    }


def get_available_user_licenses():

    user_summary = get_zoom_user_summary()

    used_licenses = user_summary["licensed_users_count"]

    available_licenses = TOTAL_USER_LICENSES - used_licenses

    return {
        "total_licenses": TOTAL_USER_LICENSES,
        "used_licenses": used_licenses,
        "available_licenses": available_licenses
    }


# Find user profile by email address
def get_zoom_user_profile(email):
    """
    Retrieve a Zoom user's profile using their email address.
    """
    return zoom_api_call("GET", f"/users/{email}")


# Serach user profile by email address and return a simplified summary
def search_zoom_user_profile(email):
    try:
      profile = get_zoom_user_profile(email)

    except RuntimeError as e:
      if "HTTP 404" in str(e):
        return {
            "found": False,
            "message": "No Zoom user found with this email address."
          }
      raise

    user_types = {
        1: "Basic",
        2: "Licensed",
        3: "On-Prem"
      }

    return {
        "name": profile.get("display_name"),
        "email": profile.get("email"),
        "status": profile.get("status"),
        "license_type": user_types.get(
            profile.get("type"), "Unknown"
        )
    }