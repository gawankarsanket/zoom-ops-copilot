from tools.room_tools import get_zoom_room_type_summary

result = get_zoom_room_type_summary()

print("\nZoom Room Type Summary")
print("----------------------")

for room_type, count in result["room_type_breakdown"].items():
    print(f"{room_type}: {count}")

print(f"\nTotal Across Categories: {result['total_rooms']}")