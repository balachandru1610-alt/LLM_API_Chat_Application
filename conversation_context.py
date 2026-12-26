
# Module 03 - Stage 4
# Understanding Conversation Context

conversation_history = []


def add_message(role, content):
    conversation_history.append({
        "role": role,
        "content": content
    })


def generate_mock_response(user_message):

    if "my name is" in user_message.lower():

        name = user_message.split("is", 1)[1].strip()

        return "Nice to meet you, " + name + "!"

    elif "what is my name" in user_message.lower():

        for message in conversation_history:

            if message["role"] == "user":
                previous_message = message["content"].lower()

                if "my name is" in previous_message:
                    name = message["content"].split("is", 1)[1].strip()
                    return "Your name is " + name + "."

        return "I don't know your name yet."

    else:
        return "I received your message: " + user_message


print("AI Conversation Context Demo")
print("-----------------------------")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Chat ended.")
        break

    add_message("user", user_input)

    response = generate_mock_response(user_input)

    add_message("assistant", response)

    print("Assistant:", response)
