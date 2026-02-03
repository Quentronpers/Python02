
def check_temperature(temp_str: str) -> str:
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
