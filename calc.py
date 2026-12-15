
def calc(a, b, operation):
    """Calculator supporting addition, subtraction, multiplication, and division."""
    if type(a) not in (int, float) or type(b) not in (int, float):
        raise TypeError("Both operands must be numbers.")

    if operation == "+":
        return a + b

    elif operation == "-":
        return a - b

    elif operation == "*":
        return a * b

    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b

    else:
        raise ValueError("Unsupported operation.")


def main():
    print("Python Calculator")
    print("Operations: +, -, *, /")
    print("Type exit to quit.")

    while True:
        operation = input("Enter operation: ").strip()

        if operation.lower() == "exit":
            print("Goodbye!")
            break

        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            result = calc(a, b, operation)
            print("Result:", result)

        except (ValueError, TypeError, ZeroDivisionError) as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
