# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 1
# Question: 1.1
# Program: Menu-Driven Number Theory & Pattern Suite

import math

def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        if n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        else:
            divisor += 1
    return factors

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime factors and prime check")
    print("2. Armstrong and palindrome check")
    print("3. GCD and LCM")
    print("4. Numeric pyramid pattern")
    print("5. Future option")
    print("6. Exit")

    choice_text = input("Enter your choice: ").strip()
    if not choice_text.isdigit():
        print("Invalid input. Enter a menu number.")
        continue

    choice = int(choice_text)

    if choice == 1:
        try:
            num = int(input("Enter a positive integer: "))
            if num <= 0:
                print("Please enter a number greater than zero.")
                continue
            is_prime = num > 1 and all(num % i != 0 for i in range(2, math.isqrt(num) + 1))
            print("Prime number:", "Yes" if is_prime else "No")
            print("Prime factors:", prime_factors(num) if num > 1 else "No prime factors")
        except ValueError:
            print("Invalid number.")

    elif choice == 2:
        try:
            num = int(input("Enter a non-negative integer: "))
            if num < 0:
                print("Please enter a non-negative number.")
                continue
            digits = str(num)
            power = len(digits)
            armstrong_sum = sum(int(digit) ** power for digit in digits)
            print("Armstrong number:", "Yes" if armstrong_sum == num else "No")
            print("Palindrome number:", "Yes" if digits == digits[::-1] else "No")
        except ValueError:
            print("Invalid number.")

    elif choice == 3:
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            gcd_value = math.gcd(a, b)
            if a == 0 and b == 0:
                print("GCD = 0; LCM is undefined for (0, 0).")
            else:
                lcm_value = abs(a * b) // gcd_value if gcd_value else 0
                print("GCD =", gcd_value)
                print("LCM =", lcm_value)
        except ValueError:
            print("Please enter integers only.")

    elif choice == 4:
        try:
            rows = int(input("Enter number of rows: "))
            if rows <= 0:
                print("Rows must be positive.")
                continue
            for i in range(1, rows + 1):
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        except ValueError:
            print("Please enter a whole number.")

    elif choice == 5:
        pass  # Placeholder for a future menu option.

    elif choice == 6:
        print("Program terminated.")
        break
    else:
        print("Invalid choice. Try again.")
