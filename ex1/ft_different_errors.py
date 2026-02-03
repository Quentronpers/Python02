
def garden_operations(action: str) -> None:
    """
    Simulates various garden operations that trigger specific errors.

    Args:
        action (str): The name of the operation to perform.

    Raises:
        ValueError: If action is "not int" (invalid conversion).
        ZeroDivisionError: If action is "zero" (division by zero).
        FileNotFoundError: If action is "missing" (file doesn't exist).
        KeyError: If action is "key" (missing dictionary key).
    """
    if action == "not int":
        int("abc")
    elif action == "zero":
        print(10/0)
    elif action == "missing":
        open("jexistepasmdr.txt")
    elif action == "key":
        inventaire = {"Iron_shovel": 1, "Diamond_axe": 2}
        print(inventaire["Diamond_pickaxe"])
    else:
        return


def test_error_types() -> None:
    """
    Demonstrates handling of different built-in Python exceptions.

    Runs scenarios to catch ValueError, ZeroDivisionError, FileNotFoundError,
    and KeyError individually, and then demonstrates catching multiple
    errors in a single block.
    """
    print("=== Garden Error Types Demo ===\n")
    print("Testing ValueError...")
    try:
        garden_operations("not int")
    except ValueError as error:
        print(f"Caught ValueError: '{error}'\n")
    print("Testing ZeroDivisionError...")
    try:
        garden_operations("zero")
    except ZeroDivisionError as error:
        print(f"Caught ZeroDivisionError: '{error}'\n")
    print("Testing FileNotFoundError...")
    try:
        garden_operations("missing")
    except FileNotFoundError as error:
        print(f"Caught FileNotFoundError: No such file '{error}'\n")
    print("Testing KeyError...")
    try:
        garden_operations("key")
    except KeyError as error:
        print(f"Caught KeyError: {error}\n")
    print("Testing multiple errors together...")
    try:
        garden_operations("not int")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!\n")
    else:
        print("Caught no error\n")
    print("All error types tested successfully!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
