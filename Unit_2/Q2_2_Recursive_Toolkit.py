# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 2
# Question: 2.2
# Program: Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global variable

def fibonacci(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operation_count
    operation_count += 1
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low, high):
    global operation_count
    operation_count += 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}!"

def add_numbers(a, b=0):
    return a + b

def main():
    global operation_count
    while True:
        print("\n===== RECURSIVE TOOLKIT =====")
        print("1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Recursive binary search  5. Lambda/Filter/Map pipeline")
        print("6. Function arguments and scope  7. Exit")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                n = int(input("Enter number of terms (0-20): "))
                if not 0 <= n <= 20:
                    print("Enter a value from 0 to 20.")
                    continue
                print("Fibonacci:", [fibonacci(i) for i in range(n)])

            elif choice == "2":
                n = int(input("Enter a non-negative integer (0-900): "))
                if n < 0 or n > 900:
                    print("Enter a value from 0 to 900.")
                    continue
                print("Factorial:", factorial(n))

            elif choice == "3":
                values = list(map(int, input("Enter integers separated by spaces: ").split()))
                print("Recursive sum:", recursive_sum(values))

            elif choice == "4":
                values = sorted(map(int, input("Enter sorted integers: ").split()))
                target = int(input("Enter value to search: "))
                print("Index:", recursive_binary_search(values, target, 0, len(values) - 1))

            elif choice == "5":
                values = list(map(float, input("Enter numbers separated by spaces: ").split()))
                cleaned = list(filter(lambda x: x >= 0, values))
                evens = list(filter(lambda x: x % 2 == 0, cleaned))
                transformed = list(map(lambda x: round(x * 0.90, 2), evens))
                squared = list(map(lambda x: round(x ** 2, 2), evens))
                print("Non-negative values:", cleaned)
                print("Even values:", evens)
                print("Values after 10% discount:", transformed)
                print("Squares of even values:", squared)

            elif choice == "6":
                print(greet())
                print(greet(name=input("Enter your name: ")))
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))
                print("Keyword-argument addition:", add_numbers(a=a, b=b))
                print("Global operation counter:", operation_count)

            elif choice == "7":
                print("Exiting toolkit.")
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Input error:", error)

if __name__ == "__main__":
    main()
