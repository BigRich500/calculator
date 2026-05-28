def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def calculator():
    print("Simple Python Calculator")
    print("Operations: +, -, *, /")
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("Enter calculation (e.g. 5 + 3): ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        for op in ["+", "-", "*", "/"]:
            if op in user_input:
                parts = user_input.split(op)
                if len(parts) == 2:
                    try:
                        a = float(parts[0].strip())
                        b = float(parts[1].strip())
                        if op == "+":
                            result = add(a, b)
                        elif op == "-":
                            result = subtract(a, b)
                        elif op == "*":
                            result = multiply(a, b)
                        elif op == "/":
                            result = divide(a, b)
                        print(f"Result: {result}\n")
                    except ValueError as e:
                        print(f"Error: {e}\n")
                    break
        else:
            print("Invalid input. Please use format: number operator number\n")

if __name__ == "__main__":
    calculator()
