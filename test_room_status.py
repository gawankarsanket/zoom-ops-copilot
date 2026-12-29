
from tools.room_tools import get_zoom_room_status_summary

print("Testing Zoom Rooms Status Analysis...")

try:
    result = get_zoom_room_status_summary()

    print("\nStatus analysis successful!")
    print(f"Total Rooms: {result['total_rooms']}")

    print("\nRoom Status Breakdown:")

    for status, count in result["status_breakdown"].items():
        print(f"{status}: {count}")

except Exception as e:
    print(f"Status analysis failed: {e}")
