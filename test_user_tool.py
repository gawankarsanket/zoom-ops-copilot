
from tools.user_tools import get_zoom_user_summary

print("Testing Zoom User Summary tool...")

try:
    result = get_zoom_user_summary()

    print("\nTool execution successful!")
    print("\nReturned data:")

    for key, value in result.items():
        print(f"{key}: {value}")

except Exception as e:
    print(f"Tool execution failed: {e}")
