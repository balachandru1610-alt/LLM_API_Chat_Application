
# Module 03 - Stage 5
# Creating Structured JSON Responses

import json

# Create a structured AI response
ai_response = {
    "assistant_name": "AI Chat Assistant",
    "status": "success",
    "message": "Hello! How can I help you?",
    "language": "English",
    "version": 1
}

# Convert Python dictionary into JSON
json_response = json.dumps(
    ai_response,
    indent=4
)

print("Structured JSON Response")
print("------------------------")
print(json_response)
