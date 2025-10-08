# Basic Calculator Program
def main():
    print("Welcome to the Basic Calculator!")
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter an operation (+, -, *, /): ").strip()

        if operation == "+":
            result = num1 + num2
            print(f"{num1:.2f} + {num2:.2f} = {result:.2f}")
        elif operation == "-":
            result = num1 - num2
            print(f"{num1:.2f} - {num2:.2f} = {result:.2f}")
        elif operation == "*":
            result = num1 * num2
            print(f"{num1:.2f} * {num2:.2f} = {result:.2f}")
        elif operation == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                result = num1 / num2
                print(f"{num1:.2f} / {num2:.2f} = {result:.2f}")
        else:
            print("Invalid operation. Please use +, -, *, or /.")

    except ValueError:
        print("Invalid input. Please enter numeric values.")

if __name__ == "__main__":
    main()
