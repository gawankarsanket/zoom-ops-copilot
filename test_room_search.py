""" 
from tools.room_tools import search_zoom_rooms

keyword = input("Enter room name or keyword: ")

result = search_zoom_rooms(keyword)

print("\nZoom Room Search Results")
print("-----------------------")
print(f"Search Keyword: {result['search_keyword']}")
print(f"Total Matches: {result['total_matches']}")

for room in result["rooms"]:
    print(
        f"Name: {room['name']} | "
        f"Room ID: {room['room_id']} | "
        f"Status: {room['status']}"
    )

"""


from tools.room_tools import search_zoom_rooms

keyword = input("Enter room name or keyword: ").strip()

try:
    result = search_zoom_rooms(keyword)

    print("\nZoom Room Search Results")
    print("=" * 50)
    print("Search Keyword:", result["search_keyword"])
    print("Total Matches:", result["total_matches"])

    for room in result["rooms"][:10]:
        print("\nRoom Name:", room.get("name"))
        print("Zoom ID:", room.get("id"))
        print("Status:", room.get("status"))
        print("-" * 50)

        assert room.get("id"), "Zoom ID is missing!"
        

except Exception as e:
    print("\nTest failed:", e)
