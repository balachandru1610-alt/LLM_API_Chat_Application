
# Module 03 - Stage 5
# Complete Structured Response and Error Handling System

import json

MAX_LENGTH = 200


def validate_input(message):

    if not message.strip():
        raise ValueError("Message cannot be empty.")

    if len(message) > MAX_LENGTH:
        raise ValueError("Message exceeds 200 characters.")

    return True


def generate_response(message):

    response = {
        "status": "success",
        "assistant": "AI Chat Assistant",
        "user_message": message,
        "reply": "I received your message successfully."
    }

    return response


def main():

    print("AI Chat Application")
    print("-------------------")

    try:

        user_input = input("Enter your message: ")

        validate_input(user_input)

        result = generate_response(user_input)

        print("\nStructured JSON Response")
        print("------------------------")

        print(json.dumps(result, indent=4))

    except ValueError as error:

        error_response = {
            "status": "error",
            "message": str(error)
        }

        print("\nError Response")
        print("--------------")

        print(json.dumps(error_response, indent=4))

    except Exception:
        print("Unexpected error occurred.")

    finally:
        print("\nApplication execution completed.")


if __name__ == "__main__":
    main()
