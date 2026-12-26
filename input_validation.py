
# Module 03 - Stage 5
# AI Chat Application - Input Validation

MAX_LENGTH = 200


def validate_input(user_message):

    if not user_message.strip():
        return False, "Error: Message cannot be empty."

    if len(user_message) > MAX_LENGTH:
        return False, "Error: Message is too long."

    return True, "Input is valid."


print("AI Chat Application - Input Validation")
print("---------------------------------------")

user_input = input("Enter your message: ")

is_valid, message = validate_input(user_input)

print("\nValidation Result:", message)

if is_valid:
    print("Message accepted for processing.")
else:
    print("Please enter a valid message.")
