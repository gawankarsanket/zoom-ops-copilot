from tools.user_tools import search_zoom_user_profile

email = input("Enter user email: ").strip()

try:
    result = search_zoom_user_profile(email)

    print("\nZoom User Profile")
    print("=" * 40)

    for key, value in result.items():
        print(f"{key}: {value}")

except Exception as e:
    print("Test failed:", e)