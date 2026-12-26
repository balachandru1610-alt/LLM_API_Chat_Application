
# Module 03 - Stage 5
# API Usage and Cost Management

# Illustrative prices per 1 million tokens (USD)
INPUT_PRICE = 1.00
OUTPUT_PRICE = 4.00

input_tokens = 0
output_tokens = 0

print("AI API Usage Tracker")
print("--------------------")

# Simulated usage data
requests = [
    {"input": 100, "output": 50},
    {"input": 200, "output": 100},
    {"input": 150, "output": 75}
]

for request in requests:
    input_tokens += request["input"]
    output_tokens += request["output"]

total_tokens = input_tokens + output_tokens

input_cost = (input_tokens / 1_000_000) * INPUT_PRICE
output_cost = (output_tokens / 1_000_000) * OUTPUT_PRICE

total_cost = input_cost + output_cost

print("Total Requests:", len(requests))
print("Input Tokens:", input_tokens)
print("Output Tokens:", output_tokens)
print("Total Tokens:", total_tokens)

print("\nEstimated Input Cost: $", round(input_cost, 6))
print("Estimated Output Cost: $", round(output_cost, 6))
print("Estimated Total Cost: $", round(total_cost, 6))

print("\nUsage tracking completed.")
