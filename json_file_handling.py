
# Module 03 - Stage 5
# Saving and Reading JSON Files

import json

# Structured assistant response
ai_response = {
    "assistant_name": "AI Chat Assistant",
    "status": "success",
    "message": "Your application is working correctly.",
    "features": [
        "Conversation Management",
        "Structured Responses",
        "Error Handling"
    ]
}

# Save data into a JSON file
with open("ai_response.json", "w", encoding="utf-8") as file:
    json.dump(ai_response, file, indent=4)

print("JSON file created successfully!")

# Read data from the JSON file
with open("ai_response.json", "r", encoding="utf-8") as file:
    loaded_data = json.load(file)

print("\nReading JSON File")
print("-----------------")

print("Assistant:", loaded_data["assistant_name"])
print("Status:", loaded_data["status"])
print("Message:", loaded_data["message"])

print("\nFeatures:")

for feature in loaded_data["features"]:
    print("-", feature)
