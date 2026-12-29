
from zoom.zoom_api import zoom_api_call
from tools.user_tools import get_zoom_user_profile

import os

from dotenv import load_dotenv
load_dotenv()


#Read total room licenses from environment variable
TOTAL_ZOOM_ROOM_LICENSES = int(os.getenv("TOTAL_ZOOM_ROOM_LICENSES", "1000"))

#Read domain names from environment variables
ZOOM_ROOM_DOMAIN_1 = os.getenv("ZOOM_ROOM_DOMAIN_1")
ZOOM_ROOM_DOMAIN_2 = os.getenv("ZOOM_ROOM_DOMAIN_2")



#### THE MAIN FUCNTION TO RETRIEVE ZOOM ROOMS AND THEIR STATUS ####

def get_zoom_rooms(limit=None):
    """
    Retrieve Zoom Rooms from the Zoom account.

    Args:
        limit: Maximum number of rooms to retrieve.
               None means retrieve all rooms.

    Returns:
        list: List of Zoom Room records.
    """

    rooms = []
    next_page_token = None

    while True:

        params = {
            "page_size": 300
        }

        if next_page_token:
            params["next_page_token"] = next_page_token

        data = zoom_api_call(
            "GET",
            "/rooms",
            params=params
        )

        if not isinstance(data, dict):
            raise RuntimeError("Unexpected response from Zoom Rooms API.")

        page_rooms = data.get("rooms", [])

        rooms.extend(page_rooms)

        if limit is not None and len(rooms) >= limit:
            return rooms[:limit]

        next_page_token = data.get("next_page_token")

        if not next_page_token:
            break
    return rooms

 #### ADDITIONAL FUNCTIONS FOR ZOOM ROOMS STATUS ANALYSIS #### 

def get_zoom_room_inventory():
    """
    Retrieve Zoom Room inventory with a limited preview.

    Returns:
        dict: Total room count and first 10 rooms.
    """

    rooms = get_zoom_rooms()

    room_details = [
        {
            "name": room.get("name", ""),
            "id": room.get("id",""),
            "status": room.get("status", "")
        }
        for room in rooms[:10]
    ]

    return {
        "total_rooms": len(rooms),
        "rooms_returned": len(room_details),
        "rooms": room_details
    }


#### A FUNCTION TO PROVIDE ZOOM ROOMS STATUS AVAILABLE / OFFLINE / IN MEETING ####

def get_zoom_room_status_summary():
    """
    Retrieve Zoom Rooms and calculate status distribution.

    Returns:
        dict: Total rooms and count grouped by status.
    """

    rooms = get_zoom_rooms()

    if not isinstance(rooms, list):
        raise RuntimeError("Unexpected Zoom Rooms data.")

    status_counts = {}

    for room in rooms:

        status = room.get("status") or "Unknown"

        status_counts[status] = status_counts.get(status, 0) + 1

    return {
        "total_rooms": len(rooms),
        "status_breakdown": status_counts
    }

#### A FUCNTION TO GET THE COUNT OF ROOMS BY STATUS (AVAILABLE / OFFLINE / IN MEETING) ####

def get_zoom_room_status_count(status):
    """
    Retrieve the count of Zoom Rooms for a specific status.

    Args:
        status: Available, InMeeting or Offline.

    Returns:
        dict: Requested status and its room count.
    """

    rooms = get_zoom_rooms()

    matching_rooms = [
        room for room in rooms
        if (room.get("status") or "Unknown").lower() == status.lower()
    ]

    return {
        "status": status,
        "count": len(matching_rooms)
    }


#### FUNCTIONS TO GET ZOOM ROOMS BY TYPE AND CALCULATE LICENSE USAGE ###
def get_zoom_rooms_by_type(room_type):
    """
    Retrieve all Zoom Rooms for a specific room type.
    Handles pagination.
    """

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



def get_available_zoom_room_licenses():
    """
    Calculate available Zoom Room licenses.
    Only ZoomRoom and Kiosk types consume licenses.
    """

    zoom_rooms = get_zoom_rooms_by_type("ZoomRoom")
    kiosk_rooms = get_zoom_rooms_by_type("Kiosk")

    used_licenses = len(zoom_rooms) + len(kiosk_rooms)

    return {
        "total_licenses": TOTAL_ZOOM_ROOM_LICENSES,
        "zoom_rooms": len(zoom_rooms),
        "kiosks": len(kiosk_rooms),
        "used_licenses": used_licenses,
        "available_licenses": TOTAL_ZOOM_ROOM_LICENSES - used_licenses
    }



def get_zoom_room_type_summary():
    """
    Retrieve Zoom Room counts grouped by room type.
    """

    room_types = {
        "Zoom Rooms": "ZoomRoom",
        "Kiosks": "Kiosk",
        "Scheduling Display Only": "SchedulingDisplayOnly",
        "Signage Rooms": "DigitalSignageOnly"        
    }

    summary = {}
    total_rooms = 0

    for display_name, api_type in room_types.items():

        rooms = get_zoom_rooms_by_type(api_type)

        count = len(rooms)

        summary[display_name] = count
        total_rooms += count

    return {
        "total_rooms": total_rooms,
        "room_type_breakdown": summary
    }


def search_zoom_rooms(keyword):
    """
    Search Zoom Rooms using a full or partial room name.
    Case-insensitive search.
    """

    rooms = get_zoom_rooms()

    keyword = keyword.strip().lower()

    if not keyword:
        raise ValueError("Search keyword cannot be empty.")

    matching_rooms = [
    {
        "name": room.get("name"),
        "id": room.get("id"),
        "status": room.get("status")
    }
    for room in rooms
    if keyword in (room.get("name") or "").lower()
    ]

    return {
        "search_keyword": keyword,
        "total_matches": len(matching_rooms),
        "rooms": matching_rooms
    }


def get_zoom_room_user_profile(id):

    domains = [ZOOM_ROOM_DOMAIN_1, ZOOM_ROOM_DOMAIN_2]

    for domain in domains:
        if not domain:
            continue

        email = f"rooms_{id}@{domain}"

        try:
            return get_zoom_user_profile(email)

        except RuntimeError as e:
            if "404" in str(e):
                continue
            raise

    raise RuntimeError(
        f"Zoom Room user not found for room ID: {id}"
    )