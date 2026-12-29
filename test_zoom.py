
from zoom.oauth import get_access_token
from zoom.zoom_api import zoom_api_call

print("Testing Zoom authentication...")

try:
    token = get_access_token()
    print("Zoom authentication successful!")

    print("\nFetching Zoom User Summary...")

    data = zoom_api_call("GET", "/users/summary")

    fields = [
        "licensed_users_count",
        "basic_users_count",
        "on_prem_users_count",
        "room_users_count",
        "pending_users_count",
        "join_only_users_count",
        "total_users_count",
    ]

    print("\nZoom User Summary:")
    for field in fields:
        print(f"{field}: {data.get(field, 'Not available')}")

    print("\nZoom API test completed successfully!")

except Exception as e:
    print(f"\nTest failed: {e}")
