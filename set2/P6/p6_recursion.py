# Base case: n == 0 (returns 1)
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: n == 1 (returns 0) and n == 2 (returns 1)
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n == 0 (returns 0)
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: the list is empty (returns False) or the first item is the target (returns True)
# Recursive call: search(items[1:], target)
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def ask_number(message, minimum):
    while True:
        try:
            number = int(input(message))
            if number < minimum:
                print(f"Please enter a whole number that is {minimum} or higher.")
            else:
                return number
        except ValueError:
            print("Invalid input! Please type a whole number.")


def run_factorial():
    n = ask_number("Enter n: ", 0)
    print(f"{n}! = {factorial(n)}")


def run_fibonacci():
    n = ask_number("Enter n: ", 1)
    print(f"The {n}th Fibonacci number is {fibonacci(n)}")
    print(f"First {n} term(s):")
    terms = []
    for i in range(1, n + 1):
        terms.append(str(fibonacci(i)))
    print(", ".join(terms))


def run_sum_numbers():
    n = ask_number("Enter n: ", 0)
    print(f"The sum of 1 to {n} is {sum_numbers(n)}")


def run_search():
    while True:
        try:
            text = input("Enter numbers separated by spaces: ")
            items = [int(x) for x in text.split()]
            if len(items) == 0:
                print("Please enter at least one number.")
            else:
                break
        except ValueError:
            print("Invalid input! Please type whole numbers only.")
    target = ask_number("Enter the number to search for: ", -999999999)
    print(f"Found {target}? {search(items, target)}")


def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of 1 to n")
        print("4. Search a list")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            run_factorial()
        elif choice == "2":
            run_fibonacci()
        elif choice == "3":
            run_sum_numbers()
        elif choice == "4":
            run_search()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()
