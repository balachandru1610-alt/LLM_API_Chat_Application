
# Module 03 - Stage 4
# Display and Filter Chat History

conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]


def add_message(role, content):
    conversation_history.append({
        "role": role,
        "content": content
    })


def display_all_messages():
    print("\nComplete Conversation History")
    print("------------------------------")

    for message in conversation_history:
        print(message["role"], ":", message["content"])


def display_user_messages():
    print("\nUser Messages")
    print("-------------")

    for message in conversation_history:
        if message["role"] == "user":
            print(message["content"])


def display_assistant_messages():
    print("\nAssistant Messages")
    print("------------------")

    for message in conversation_history:
        if message["role"] == "assistant":
            print(message["content"])


# Add sample messages
add_message("user", "Hello!")
add_message("assistant", "Hello! How can I help?")
add_message("user", "What is Python?")
add_message("assistant", "Python is a programming language.")
add_message("user", "What is AI?")
add_message("assistant", "AI stands for Artificial Intelligence.")


# Display filtered messages
display_user_messages()
display_assistant_messages()
display_all_messages()
