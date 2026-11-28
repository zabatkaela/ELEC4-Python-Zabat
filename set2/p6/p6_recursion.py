
# Name: Kaela Ashley Nicole R. Zabat
# Section: IV-BSIT-C
# Activity: P6 - Recursion Toolkit
# Date: November 27, 2026


# Base case: When n is 0 or 1, return 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Base case: When n is 0 or 1, return n.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n == 0 or n == 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: When n is 0, return 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base cases: Empty list or the first item matches.
# Recursive call: search(items[1:], target).
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Accept and validate integer input.
def get_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))

            if minimum <= number <= maximum:
                return number

            print(f"Please enter a number from {minimum} to {maximum}.")

        except ValueError:
            print("Invalid input. Please enter a whole number.")


# Display the main menu and run the selected function.
def main():
    print("========================================")
    print("           RECURSION TOOLKIT")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P6")
    print("========================================")

    while True:
        print("\n============= MAIN MENU =============")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")
        print("=====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\n===== FACTORIAL =====")

            n = get_number("Enter a number (0-100): ", 0, 100)

            print(f"Factorial of {n}: {factorial(n)}")

        elif choice == "2":
            print("\n===== FIBONACCI =====")

            n = get_number("Enter a number (1-30): ", 1, 30)

            sequence = [fibonacci(i) for i in range(n)]

            print(f"Fibonacci number F({n}): {fibonacci(n)}")
            print(f"First {n} terms: {sequence}")

        elif choice == "3":
            print("\n===== SUM OF NUMBERS =====")

            n = get_number("Enter a number (1-500): ", 1, 500)

            print(f"Sum of numbers from 1 to {n}: {sum_numbers(n)}")

        elif choice == "4":
            print("\n===== RECURSIVE SEARCH =====")

            try:
                items = list(map(int, input(
                    "Enter numbers separated by spaces: "
                ).split()))

                if not items or len(items) > 500:
                    print("Please enter 1 to 500 numbers.")
                    continue

                target = int(input("Enter the number to search: "))

                result = search(items, target)

                print("List:", items)
                print("Target:", target)
                print("Search result:", result)

                if result:
                    print("The number was found in the list.")
                else:
                    print("The number was not found in the list.")

            except ValueError:
                print("Invalid input. Please enter whole numbers only.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
