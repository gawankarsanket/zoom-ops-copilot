from tools.user_tools import get_available_user_licenses

result = get_available_user_licenses()

print("\nUser License Summary")
print("--------------------")
print(f"Total Licenses: {result['total_licenses']}")
print(f"Used Licenses: {result['used_licenses']}")
print(f"Available Licenses: {result['available_licenses']}")