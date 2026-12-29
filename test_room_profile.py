
from tools.room_tools import get_zoom_room_user_profile

# Zoom API's original "id" for D404
zoom_room_id = "r3LgNUZXT76oODFFHDiCTA"

try:
    print("Testing Zoom Room User Profile")
    print("=" * 50)

    profile = get_zoom_room_user_profile(zoom_room_id)

    print("\nProfile retrieved successfully!")
    print("-" * 50)

    print("Name:", profile.get("first_name"), profile.get("last_name"))
    print("Email:", profile.get("email"))
    print("Zoom User ID:", profile.get("id"))

    print("\nPMI Details")
    print("-" * 50)
    print("PMI Enabled:", profile.get("use_pmi"))
    print("PMI Number:", profile.get("pmi"))
    print("Personal Meeting URL:", profile.get("personal_meeting_url"))

    print("-" * 50)

except Exception as e:
    print("\nTest failed!")
    print("Error:", e)
