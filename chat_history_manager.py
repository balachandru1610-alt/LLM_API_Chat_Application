
# Module 03 - Stage 4
# Chat History Management

conversation_history = []

MAX_MESSAGES = 4


def add_message(role, content):

    message = {
        "role": role,
        "content": content
    }

    conversation_history.append(message)

    # Keep only the latest messages
    if len(conversation_history) > MAX_MESSAGES:
        conversation_history.pop(0)


def display_history():

    print("\nCurrent Chat History")
    print("--------------------")

    for message in conversation_history:
        print(message["role"], ":", message["content"])

    print("\nTotal stored messages:", len(conversation_history))


# Add sample messages
add_message("user", "Hello")
add_message("assistant", "Hello! How can I help?")
add_message("user", "What is Python?")
add_message("assistant", "Python is a programming language.")
add_message("user", "What is AI?")
add_message("assistant", "AI means Artificial Intelligence.")

display_history()
