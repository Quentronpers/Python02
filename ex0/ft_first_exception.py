
def check_temperature(temp_str: str) -> str:
    """
    Validates a temperature input for the garden.

    Converts the input string to an integer and checks if it falls within
    the safe range for plants (0°C to 40°C).

    Args:
        temp_str (str): The temperature input as a string.

    Returns:
        str: A success message if valid, or an error message if invalid
             (non-numeric or out of bounds).
    """
    try:
        temp_int = int(temp_str)
    except ValueError:
        return f"Error: {temp_str} is not a valid number\n"
    else:
        if 0 <= temp_int <= 40:
            return f"Temperature {temp_int}°C is perfect for plants!\n"
        elif temp_int < 0:
            return f"Error: {temp_int}°C is too cold for plants (min 0°C)\n"
        else:
            return f"Error: {temp_int}°C is too hot for plants (max 40°C)\n"


def test_temperature_input() -> None:
    """
    Runs test scenarios for the temperature checker.

    Tests valid numbers, non-numeric strings, and extreme values to ensure
    the program handles all inputs gracefully without crashing.
    """
    print("=== Garden Temperature Checker ===\n")
    test_table = ["25", "abc", "100", "-50"]
    for temp in test_table:
        print(f"Testing temperature: {temp}")
        print(check_temperature(temp))
    print("All tests completed - program didn't crash!")


def main() -> None:
    test_temperature_input()


if __name__ == "__main__":
    main()
