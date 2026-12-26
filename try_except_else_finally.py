
# Module 03 - Stage 5
# Try, Except, Else and Finally

print("AI Chat Application - Exception Handling")
print("-----------------------------------------")

try:
    number1 = int(input("Enter the first number: "))
    number2 = int(input("Enter the second number: "))

    result = number1 / number2

except ValueError:
    print("Error: Please enter valid numbers.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

else:
    print("Calculation successful!")
    print("Result:", result)

finally:
    print("Program execution completed.")
