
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


def main():
    print("========================================")
    print("           RECURSION TOOLKIT")
    print("========================================")
    print("Name: Kaela Ashley Nicole R. Zabat")
    print("Section: IV-BSIT-C")
    print("Activity: P6")
    print("========================================")

    print("Factorial of 5:", factorial(5))
    print("Fibonacci of 6:", fibonacci(6))
    print("Sum of numbers from 1 to 5:", sum_numbers(5))

    items = [10, 20, 30, 40, 50]

    print("List:", items)
    print("Search for 30:", search(items, 30))
    print("Search for 100:", search(items, 100))


if __name__ == "__main__":
    main()
