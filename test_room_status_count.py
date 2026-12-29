from tools.room_tools import get_zoom_room_status_count

for status in ["Available", "InMeeting", "Offline"]:

    result = get_zoom_room_status_count(status)

    print(f"{result['status']}: {result['count']}")