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


def scientific_calculate(func_name: str, value: float) -> float:
    """Perform a single-value scientific operation."""
    if func_name == "sin":
        import math
        return math.sin(value)
    elif func_name == "cos":
        import math
        return math.cos(value)
    elif func_name == "tan":
        import math
        return math.tan(value)
    elif func_name == "sqrt":
        if value < 0:
            raise ValueError("Cannot calculate square root of negative number.")
        import math
        return math.sqrt(value)
    elif func_name == "log":
        if value <= 0:
            raise ValueError("Cannot calculate log of non-positive number.")
        import math
        return math.log10(value)
    elif func_name == "ln":
        if value <= 0:
            raise ValueError("Cannot calculate natural log of non-positive number.")
        import math
        return math.log(value)
    elif func_name == "pow":
        return value ** 2
    elif func_name == "inv":
        if value == 0:
            raise ZeroDivisionError("Cannot calculate reciprocal of zero.")
        return 1.0 / value
    else:
        raise ValueError(f"Unsupported scientific function: '{func_name}'")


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
        first_input = input("\nEnter first number (or 'm+' to save current result, 'mr' to recall memory, 'mc' to clear, or 'f' for function): ").strip()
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
        elif first_input.lower() == "f":
            func = input("Enter function name (sin, cos, tan, sqrt, log, ln, inv, sq2): ").strip()
            if func:
                try:
                    result = scientific_calculate(func, 0.0)
                    print(f"{func}(0) = {result}")
                except ValueError as e:
                    print(f"Error: {e}")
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
