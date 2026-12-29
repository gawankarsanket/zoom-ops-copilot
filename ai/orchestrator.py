
import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from tools.user_tools import get_zoom_user_summary
from tools.room_tools import get_zoom_room_inventory
from tools.room_tools import get_zoom_room_status_summary
from tools.room_tools import get_zoom_room_status_count
from tools.user_tools import get_available_user_licenses    
from tools.room_tools import get_available_zoom_room_licenses
from tools.room_tools import get_zoom_room_type_summary
from tools.room_tools import search_zoom_rooms
from tools.user_tools import search_zoom_user_profile

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL = os.getenv("OPENAI_MODEL", "gpt-5.4-nano")


# Functions available to the AI
TOOLS = [
    {
        "type": "function",
        "name": "get_zoom_user_summary",
        "description": (
            "Retrieve account-level user statistics "
            "from the Zoom account."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    },
    
    {
        "type": "function",
        "name": "get_zoom_room_inventory",
        "description": (
            "Retrieve Zoom Rooms inventory, including total room count "
            "and a preview of room names, IDs and statuses. "
            "Use this for questions about Zoom Rooms, room counts "
            "or listing Zoom Rooms."
        ),
        "parameters": {
            "type": "object",
            "properties": {},
            "required": [],
            "additionalProperties": False
        },
        "strict": True
    },

    {
    "type": "function",
    "name": "get_zoom_room_status_summary",
    "description": (
        "Analyze Zoom Rooms by their current status. "
        "Returns total room count and counts grouped by status, "
        "such as Available, InMeeting and Offline. "
        "Use this when users ask about room availability, "
        "offline rooms or room status breakdown."
    ),
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "get_zoom_room_status_count",
    "description": (
        "Get the count of Zoom Rooms for a specific status. "
        "Use this when the user asks how many rooms are Available, "
        "InMeeting or Offline. Return only the requested status count, "
        "not the complete status breakdown."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "status": {
                "type": "string",
                "enum": ["Available", "InMeeting", "Offline"]
            }
        },
        "required": ["status"],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "get_available_zoom_room_licenses",
    "description": "Get Zoom Room license allocation, including total Zoom Rooms, Kiosks, used licenses, and available licenses.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "get_available_user_licenses",
    "description": "Get the total, used, and available Zoom user license counts.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "get_zoom_room_type_summary",
    "description": "Get the complete Zoom Room inventory breakdown by room type, including Zoom Rooms, Kiosks, Scheduling Display Only, and Signage Rooms.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "search_zoom_rooms",
    "description": (
        "Search Zoom Rooms by full or partial room name. "
        "Use this when an administrator wants to find a specific room. "
        "Returns matching room names, IDs and statuses. "
        "Do not retrieve room profiles or PMI details during search."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "keyword": {
                "type": "string",
                "description": "Full or partial Zoom Room name to search."
            }
        },
        "required": ["keyword"],
        "additionalProperties": False
    },
    "strict": True
    },

    {
    "type": "function",
    "name": "search_zoom_user_profile",
    "description": (
        "Search for a Zoom user using their exact email address. "
        "Returns the user's name, email, account status and license type. "
        "Use this when an administrator asks to check a user's profile, "
        "account status or license assignment. "
        "Does not return personal meeting information."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The exact email address of the Zoom user."
            }
        },
        "required": ["email"],
        "additionalProperties": False
    },
    "strict": True
    }
]


# Python functions mapped to AI tool names
TOOL_FUNCTIONS = {
    "get_zoom_user_summary": get_zoom_user_summary,
    "get_zoom_room_inventory": get_zoom_room_inventory,
    "get_zoom_room_status_summary": get_zoom_room_status_summary,
    "get_zoom_room_status_count": get_zoom_room_status_count,
    "get_available_user_licenses": get_available_user_licenses,
    "get_available_zoom_room_licenses": get_available_zoom_room_licenses,
    "get_zoom_room_type_summary": get_zoom_room_type_summary,
    "search_zoom_rooms": search_zoom_rooms,
    "search_zoom_user_profile": search_zoom_user_profile

}


def ask_copilot(user_message):

    response = client.responses.create(
    model=MODEL,
    instructions="""
    You are Zoom Ops Copilot, an assistant for Zoom administrators.

    Rules:
    1. Use the available Python tools to retrieve live Zoom account data.
    2. Never invent or assume Zoom statistics.
    3. Answer only what the user asks for.
    4. If the user asks for licensed users, report only licensed_users_count.
    5. If the user asks for licensed and basic users, report only those two metrics.
    6. If the user asks for a complete summary, report all available metrics.
    7. Present numbers clearly and professionally.
    8. If the user asks about available user licenses, use get_available_user_licenses.
    9. If the user asks about available Zoom Room licenses, use get_available_zoom_room_licenses.
    10. If the user asks for a combined user and Zoom Room license summary, call BOTH get_available_user_licenses and get_available_zoom_room_licenses.
    11. Do not use get_zoom_user_summary when the user specifically asks about available license capacity.
    12. When the user asks for Zoom Room inventory by type or room category, use get_zoom_room_type_summary.

    PORTAL INSTRUCTIONS:
    1. Meeting Details:
    - If the user asks for Zoom Room meeting details, PMI,
    personal meeting URL, or meeting passcode:
    - Do not call Zoom profile lookup tools.
    - Direct the user to the Meeting Details Portal.
    - Include this URL in your response:
    https://<Meeting Details Portal URL>
    2. Activation Code:
    - If the user asks to generate, retrieve, or check
    a Zoom Room activation code:
    - Do not attempt to generate or retrieve the code.
    - Direct the user to the Activation Code Portal.
    - Include this URL in your response:
    https://<Activation Code Portal URL>
    3. Room Search and Status:
    - Continue using Zoom API tools for room searches,
    room inventory, and room status queries.
    - Do not redirect these requests to the portals.
    """,
    input=user_message,
    tools=TOOLS
)

    # Check whether the AI requested a tool
    tool_calls = [
        item for item in response.output
        if item.type == "function_call"
    ]

    # No tool requested: return normal AI response
    if not tool_calls:
        return response.output_text

    # Execute requested tools
    tool_outputs = []

    for tool_call in tool_calls:

        function_name = tool_call.name
        arguments = json.loads(tool_call.arguments)

        
        if function_name not in TOOL_FUNCTIONS:
            raise ValueError(f"Unknown tool: {function_name}")

        result = TOOL_FUNCTIONS[function_name](**arguments)

        

        tool_outputs.append({
            "type": "function_call_output",
            "call_id": tool_call.call_id,
            "output": json.dumps(result)
        })

    # Send tool results back to the AI
    final_response = client.responses.create(
        model=MODEL,
        input=[
            *response.output,
            *tool_outputs
        ],
        instructions="""
            You are Zoom Ops Copilot, an assistant for Zoom administrators.
        
            Rules:
            1. Use the available Python tools to retrieve live Zoom account data.
            2. Never invent or assume Zoom statistics.
            3. Answer only what the user asks for.
            4. If the user asks for licensed users, report only licensed_users_count.
            5. If the user asks for licensed and basic users, report only those two metrics.
            6. If the user asks for a complete summary, report all available metrics.
            7. Present numbers clearly and professionally.
            """,
        #tools=TOOLS
    )

    

    return final_response.output_text
