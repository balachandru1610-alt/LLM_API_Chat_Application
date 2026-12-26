def generate_mock_response(user_message):

    response = (
        "Hello! I am your AI Chat Assistant. "
        "Your message was: " + user_message
    )

    return response


user_input = input("Enter your question: ")

answer = generate_mock_response(user_input)

print("\nAI Assistant:")
print(answer)