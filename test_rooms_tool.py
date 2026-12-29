
from tools.room_tools import get_zoom_rooms

print("Testing Zoom Rooms retrieval...")

try:
    rooms = get_zoom_rooms()

    print("\nZoom Rooms retrieval successful!")
    print(f"Total Rooms: {len(rooms)}")

    print("\nFirst 5 Rooms:")

    for room in rooms[:5]:
        print(
            f"Name: {room.get('name')} | "
            f"ID: {room.get('id')} | "
            f"Status: {room.get('status')} |"
            f"Type: {room.get('type')}"
        )

        print("Full API Response:", room)
        print("-" * 80)

except Exception as e:
    print(f"Room retrieval failed: {e}")
