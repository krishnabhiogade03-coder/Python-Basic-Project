import math
import random

# Dictionary to store history
history = {}

# Function for Basic Arithmetic
def basic_calculator():
    try:
        num1 = float(input("Enter First Number: "))
        num2 = float(input("Enter Second Number: "))

        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        choice = int(input("Choose Operation: "))

        if choice == 1:
            result = num1 + num2
        elif choice == 2:
            result = num1 - num2
        elif choice == 3:
            result = num1 * num2
        elif choice == 4:
            result = num1 / num2
        else:
            print("Invalid Choice")
            return None

        print("Result =", result)
        return result

    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except ValueError:
        print("Invalid Input.")
    return None


# Function for Scientific Calculation
def scientific_calculator():
    try:
        num = float(input("Enter a Number: "))

        print("Square Root =", math.sqrt(num))
        print("Square =", math.pow(num, 2))

        return math.pow(num, 2)

    except ValueError:
        print("Invalid Input.")


# Function for Random Number
def random_number():
    num = random.randint(1, 100)
    print("Random Number =", num)
    return num


# Main Program
while True:

    print("\n===== Smart Calculator =====")
    print("1. Basic Arithmetic")
    print("2. Scientific Calculation")
    print("3. Generate Random Number")
    print("4. Store Result")
    print("5. View History")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if(choice == 1):
        result = basic_calculator()

    elif(choice == 2):
        result = scientific_calculator()

    elif(choice == 3):
        result = random_number()

    elif(choice == 4):
        time = input("Enter Date & Time (Example: 26-06-2026 10:30 AM): ")

        if 'result' in locals():
            history[time] = result
            print("Result Stored Successfully!")
        else:
            print("No Result Available to Store.")

    elif(choice == 5):
        print("\nHistory")
        if history == {}:
            print("No History Found.")
        else:
            for key, value in history.items():
                print(key, ":", value)

    elif(choice == 6):
        print("Thank You!")
        break

    else:
        print("Invalid Choice")