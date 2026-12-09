def calculate(a: float, b: float, operator: str) -> float:
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b
    else:
        raise ValueError(f"Unsupported operator: '{operator}'")


MEMORY = 0.0  # Global memory storage


def save_to_memory(value: float) -> None:
    """Save the given value to memory."""
    global MEMORY
    MEMORY = value
    print(f"Memory saved: {MEMORY}")


def recall_from_memory() -> float:
    """Recall the stored memory value."""
    return MEMORY


def add_to_memory(value: float) -> None:
    """Add the given value to existing memory."""
    global MEMORY
    MEMORY += value
    print(f"Memory updated: {MEMORY}")


def clear_memory() -> None:
    """Clear the memory storage."""
    global MEMORY
    MEMORY = 0.0
    print("Memory cleared: 0.0")


import sys


def main() -> None:
    # Check for command-line arguments
    if len(sys.argv) == 4:
        try:
            num1 = float(sys.argv[1])
            operator = sys.argv[2]
            num2 = float(sys.argv[3])
            result = calculate(num1, num2, operator)
            print(f"Result: {result}")
            return
        except ZeroDivisionError as err:
            print(f"Math error: {err}")
            return
        except ValueError as err:
            print(f"Input error: {err}")
            return

    print("Scientific Calculator (+, -, *, /) with Memory — type 'q' to quit")
    print("Scientific functions: 'sin', 'cos', 'tan', 'sqrt', 'log', 'ln', 'inv', 'sq2'")

    while True:
        first_input = input("\nEnter first number (or 'm+' to save current result, 'mr' to recall memory, 'mc' to clear): ").strip()
        if first_input.lower() == "q":
            break
        elif first_input.lower() == "m+":
            save_to_memory(recall_from_memory())
            continue
        elif first_input.lower() == "mr":
            print(f"Recall memory: {recall_from_memory()}")
            continue
        elif first_input.lower() == "mc":
            clear_memory()
            continue

        operator = input("Enter operator (+, -, *, /): ").strip()
        if operator.lower() == "q":
            break

        second_input = input("Enter second number (or 'm+' to save current result, 'mr' to recall memory, 'mc' to clear): ").strip()
        if second_input.lower() == "q":
            break
        elif second_input.lower() == "m+":
            save_to_memory(recall_from_memory())
            continue
        elif second_input.lower() == "mr":
            print(f"Recall memory: {recall_from_memory()}")
            continue
        elif second_input.lower() == "mc":
            clear_memory()
            continue

        try:
            num1 = float(first_input)
            num2 = float(second_input)
            result = calculate(num1, num2, operator)
            print(f"Result: {result}")
        except ValueError as err:
            print(f"Input error: {err}")
        except ZeroDivisionError as err:
            print(f"Math error: {err}")


if __name__ == "__main__":
    main()
