def calculator():
    print("=== Easy Python Calculator ===")
    print("Operations available: +, -, *, /")
    print("------------------------------")

    while True:
        try:
            # 1. Get the numbers and operation from the user
            num1 = float(input("Enter first number: "))
            op = input("Enter operation (+, -, *, /): ")
            num2 = float(input("Enter second number: "))

            # 2. Perform the math based on the operation
            if op == '+':
                result = num1 + num2
            elif op == '-':
                result = num1 - num2
            elif op == '*':
                result = num1 * num2
            elif op == '/':
                # Catch division by zero to prevent a crash
                if num2 == 0:
                    print("Error: Cannot divide by zero!\n")
                    continue
                result = num1 / num2
            else:
                print("Invalid operation. Please use +, -, *, or /.\n")
                continue

            # 3. Print the result
            print(f"Result: {num1} {op} {num2} = {result}\n")

        except ValueError:
            # This triggers if the user types a letter instead of a number
            print("Invalid input. Please enter numbers only.\n")

        # 4. Ask if they want to calculate something else
        again = input("Do you want to calculate again? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break

# Run the app
if __name__ == "__main__":
    calculator()
