
# Name: Maricar Untalan Vinluan
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: November 22, 2026


# Factorial
# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial of n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Fibonacci
# Base case: If n is 0, return 0. If n is 1, return 1.
# Recursive call: Add the previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Display Fibonacci Sequence
# Base case: If n is 0, return an empty list.
# Recursive call: Generate previous terms and append the next term.
def fibonacci_sequence(n):
    if n == 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    else:
        sequence = fibonacci_sequence(n - 1)
        sequence.append(sequence[-1] + sequence[-2])
        return sequence


# Sum of Numbers
# Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers before it.
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Recursive Search
# Base case: If the list is empty, return False.
# Recursive call: Check the first item, then search the remaining items.
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Main Menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of Numbers")
        print("[4] Recursive Search")
        print("[5] Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        elif choice == "2":
            try:
                number = int(input("Enter the number of terms: "))

                if number <= 0:
                    print("Please enter a number greater than 0.")
                else:
                    print("Fibonacci Number:", fibonacci(number - 1))
                    print("First", number, "Fibonacci Terms:")
                    print(*fibonacci_sequence(number))

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        elif choice == "3":
            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        elif choice == "4":
            numbers = [10, 20, 30, 40, 50]

            try:
                target = int(input("Enter a number to search: "))

                print("List:", numbers)

                if search(numbers, target):
                    print(target, "was found in the list.")
                else:
                    print(target, "was not found in the list.")

            except ValueError:
                print("Invalid input! Please enter a whole number.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice! Please select from 1 to 5.")


if __name__ == "__main__":
    main()
