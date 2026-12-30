
# Syntecxhub Python Programming Internship
# Project: Simple Calculator

# Addition function
def add(a, b):
    return a + b

# Subtraction function
def subtract(a, b):
    return a - b

# Multiplication function
def multiply(a, b):
    return a * b

# Division function
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero!"
    return a / b


# Main calculator program
def calculator():

    while True:
        print("\n==============================")
        print("       SIMPLE CALCULATOR")
        print("==============================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Clear")
        print("6. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "6":
            print("Thank you for using the calculator!")
            break

        elif choice == "5":
            print("\nCalculator cleared!")
            continue

        elif choice in ["1", "2", "3", "4"]:

            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    print("Result =", add(num1, num2))

                elif choice == "2":
                    print("Result =", subtract(num1, num2))

                elif choice == "3":
                    print("Result =", multiply(num1, num2))

                elif choice == "4":
                    print("Result =", divide(num1, num2))

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        else:
            print("Invalid choice! Please select 1 to 6.")


# Run the calculator
calculator()
