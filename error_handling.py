
# Module 03 - Stage 5
# Python Error Handling

print("AI Chat Application - Error Handling")
print("------------------------------------")

try:
    number1 = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))

    result = number1 / number2

    print("Result:", result)

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

print("Application is still running.")
