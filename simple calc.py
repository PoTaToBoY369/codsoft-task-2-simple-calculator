# simple_calculator.py

def calculate(a, b, operator):
    operations = {
        "+": a + b,
        "-": a - b,
        "*": a * b,
        "/": a / b if b != 0 else None
    }
    return operations.get(operator)

def main():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        operator = input("Operation (+ - * /): ")

        result = calculate(a, b, operator)

        if result is None:
            print("Error: Division by zero or invalid operation.")
        else:
            print(f"Result: {a} {operator} {b} = {result}")

    except ValueError:
        print("Error: Invalid numeric input.")

if __name__ == "__main__":
    main()
