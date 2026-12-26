
# Module 03 - Stage 4
# Basic Token Usage Estimation

conversation_history = [
    {
        "role": "user",
        "content": "Hello, how are you?"
    },
    {
        "role": "assistant",
        "content": "I am fine. How can I help you?"
    },
    {
        "role": "user",
        "content": "Explain Artificial Intelligence."
    },
    {
        "role": "assistant",
        "content": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence."
    }
]

total_words = 0
total_characters = 0

for message in conversation_history:

    content = message["content"]

    words = len(content.split())
    characters = len(content)

    total_words += words
    total_characters += characters

    print("Role:", message["role"])
    print("Words:", words)
    print("Characters:", characters)
    print()

print("-----------------------------")
print("Conversation Usage Summary")
print("-----------------------------")
print("Total messages:", len(conversation_history))
print("Total words:", total_words)
print("Total characters:", total_characters)

# Rough educational estimate only
estimated_tokens = round(total_words * 1.3)

print("Estimated tokens:", estimated_tokens)
print("Note: This is not an exact API token count.")
