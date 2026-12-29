import traceback

from ai.orchestrator import ask_copilot

print("\n================================")
print("       ZOOM OPS COPILOT")
print("================================")
print("Type 'exit' to quit.\n")

while True:

    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("Copilot: Goodbye!")
        break

    try:
        answer = ask_copilot(user_message)
        print(f"\nCopilot: {answer}\n")

    except Exception as e:
        print(f"\nError: {e}\n")
        traceback.print_exc()
