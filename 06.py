import random
import math

# Create an empty set
numbers = set()

try:
    print("Enter 10 numbers:")

    # Take 10 numbers from the user
    for i in range(10):
        num = int(input(f"Number {i+1}: "))
        numbers.add(num)      # Duplicate numbers are removed automatically

    print("\nUnique Numbers (Set):", numbers)

    # Convert set to tuple
    num_tuple = tuple(numbers)
    print("Tuple:", num_tuple)

    if len(num_tuple) >= 3:
        print("3 Random Numbers:", random.sample(num_tuple, 3))
    else:
        print("Not enough unique numbers to pick 3.")

    total = sum(num_tuple)
    print("Sum =", total)
    print("Square Root of Sum =", math.sqrt(total))

except ValueError:
    print("Invalid Input! Please enter numbers only.")

except Exception as e:
    print("Error:", e)