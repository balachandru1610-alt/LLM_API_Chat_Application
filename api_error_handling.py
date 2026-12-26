
# Module 03 - Stage 5
# Simulating Common LLM API Errors

def handle_api_error(error_type):

    if error_type == "authentication":
        print("Error 401: Invalid or missing API key.")

    elif error_type == "rate_limit":
        print("Error 429: API rate limit exceeded.")

    elif error_type == "invalid_request":
        print("Error 400: Invalid API request.")

    elif error_type == "server":
        print("Error 500: Internal server error.")

    elif error_type == "network":
        print("Network error: Unable to connect.")

    else:
        print("Unknown error occurred.")


print("LLM API Error Handling")
print("----------------------")

handle_api_error("authentication")
handle_api_error("rate_limit")
handle_api_error("invalid_request")
handle_api_error("server")
handle_api_error("network")
handle_api_error("unknown")
