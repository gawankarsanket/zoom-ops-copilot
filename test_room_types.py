from zoom.zoom_api import zoom_api_call


def get_rooms_by_type(room_type):

    rooms = []
    next_page_token = None

    while True:

        params = {
            "type": room_type,
            "page_size": 300
        }

        if next_page_token:
            params["next_page_token"] = next_page_token

        data = zoom_api_call("GET", "/rooms", params=params)

        rooms.extend(data.get("rooms", []))

        next_page_token = data.get("next_page_token")

        if not next_page_token:
            break

    return rooms


zoom_rooms = get_rooms_by_type("ZoomRoom")
kiosk_rooms = get_rooms_by_type("Kiosk")

print("\nZoom Room License Usage")
print("-----------------------")
print(f"Zoom Rooms: {len(zoom_rooms)}")
print(f"Kiosks: {len(kiosk_rooms)}")
print(f"Total License Consuming Rooms: {len(zoom_rooms) + len(kiosk_rooms)}")
print(f"Available Licenses: {1000 - len(zoom_rooms) - len(kiosk_rooms)}")