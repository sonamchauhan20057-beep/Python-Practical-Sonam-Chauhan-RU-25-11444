# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 2
# Question: 2.3
# Program: Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

history = []

def calculate(operation, value, second=None):
    if operation == "add":
        return value + second
    if operation == "subtract":
        return value - second
    if operation == "multiply":
        return value * second
    if operation == "divide":
        return value / second
    if operation == "power":
        return value ** second
    if operation == "sqrt":
        if value < 0:
            raise NegativeSqrtError("Square root of a negative number is not real.")
        return math.sqrt(value)
    if operation == "log":
        return math.log(value)
    if operation == "sin":
        return math.sin(math.radians(value))
    if operation == "cos":
        return math.cos(math.radians(value))
    if operation == "tan":
        return math.tan(math.radians(value))
    raise ValueError("Unknown operation.")

print("===== SCIENTIFIC CALCULATOR =====")
print("Operations: add, subtract, multiply, divide, power, sqrt, log, sin, cos, tan")
print("Type 'exit' to finish.")

while True:
    operation = input("\nEnter operation: ").strip().lower()
    if operation == "exit":
        break

    try:
        first = float(input("Enter first value: "))
        if operation in {"add", "subtract", "multiply", "divide", "power"}:
            second = float(input("Enter second value: "))
            result = calculate(operation, first, second)
        else:
            result = calculate(operation, first)

    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append({"operation": operation, "result": result})
    finally:
        print("Audit status: Calculation attempt completed.")

print("\n===== VALID CALCULATION HISTORY =====")
for item in history:
    print(item["operation"], "=", item["result"])
print("Total valid calculations:", len(history))
