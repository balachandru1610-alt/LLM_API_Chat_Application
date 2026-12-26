
# Module 03 - Stage 5
# JSON to Python Conversion

import json

# JSON response
json_data = """
{
    "assistant_name": "AI Chat Assistant",
    "status": "success",
    "message": "Your request was processed successfully.",
    "version": 1
}
"""

# Convert JSON string into Python dictionary
python_data = json.loads(json_data)

print("Converted Python Data")
print("----------------------")

print("Assistant:", python_data["assistant_name"])
print("Status:", python_data["status"])
print("Message:", python_data["message"])
print("Version:", python_data["version"])

print("\nData Type:", type(python_data))
