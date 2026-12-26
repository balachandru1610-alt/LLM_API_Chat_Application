
# Module 03 - Stage 4
# Complete Conversation Management System

conversation_history = []

MAX_MESSAGES = 10


def add_message(role, content):

    conversation_history.append({
        "role": role,
        "content": content
    })

    # Preserve the system instruction
    if len(conversation_history) > MAX_MESSAGES + 1:
        conversation_history.pop(1)


def generate_mock_response(user_message):

    message = user_message.lower()

    if "hello" in message:
        return "Hello! Welcome to the AI Chat Assistant."

    elif "python" in message:
        return "Python is a popular programming language."

    elif "artificial intelligence" in message or message == "what is ai?":
        return "Artificial Intelligence enables machines to perform intelligent tasks."

    else:
        return "I received your message: " + user_message


def display_history():

    print("\nConversation History")
    print("--------------------")

    for message in conversation_history:
        print(message["role"], ":", message["content"])

    print("\nTotal stored messages:", len(conversation_history) - 1)


# Initialize system message
add_message("system", "You are a helpful AI assistant.")

print("Welcome to the AI Chat Application!")
print("Type 'exit' to end the conversation.")
print("------------------------------------")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Chat session ended.")
        break

    add_message("user", user_input)

    response = generate_mock_response(user_input)

    add_message("assistant", response)

    print("Assistant:", response)


display_history()
