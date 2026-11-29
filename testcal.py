def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b

try:
    n1 = float(input("First number: "))
    n2 = float(input("Second number: "))
    op = input("Operation (add, subtract, multiply, divide): ")

    if op == "add": print(add(n1, n2))
    elif op == "subtract": print(subtract(n1, n2))
    elif op == "multiply": print(multiply(n1, n2))
    elif op == "divide": print(divide(n1, n2))
    else: print("Unknown operation.")
except ValueError:
    print("Invalid number input.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Thank you for using the calculator!")