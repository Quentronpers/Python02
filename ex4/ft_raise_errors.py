
def check_plant_health(plant_name: str, water_level: int,
                       sunlight_hours: int) -> str:
    """
    Validates the environmental conditions for a specific plant.

    Checks if the plant name is valid, if water level is between 1-10,
    and if sunlight is between 2-12 hours.

    Args:
        plant_name (str): The name of the plant.
        water_level (int): The current water level (1-10).
        sunlight_hours (int): The daily sunlight hours (2-12).

    Returns:
        str: A message confirming the plant is healthy.

    Raises:
        ValueError: If the name is empty or levels are out of bounds.
    """
    if not str(plant_name):
        raise ValueError("Plant name cannot be empty!")
    elif int(water_level) > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    elif int(water_level) < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")
    elif int(sunlight_hours) > 12:
        raise ValueError(f"Sunlight hours {sunlight_hours} "
                         "is too high (max 12)")
    elif int(sunlight_hours) < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} "
                         "is too low (min 2)")
    else:
        return f"Plant '{plant_name}' is healthy!\n"


def test_plant_checks() -> None:
    """
    Tests the validation logic of check_plant_health.

    Verifies that valid inputs return success and invalid inputs (empty name,
    extreme water/sun levels) raise the expected ValueErrors.
    """
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")
    try:
        check_plant_health("tomato", 5, 5)
    except ValueError:
        print("Caught an error, but program continues!\n")
    else:
        print(check_plant_health("tomato", 5, 5))
    print("Testing empty plant name...")
    try:
        check_plant_health("", 5, 5)
    except ValueError as error:
        print(f"Error: {error}\n")
    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 5)
    except ValueError as error:
        print(f"Error: {error}\n")
    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 5, -5)
    except ValueError as error:
        print(f"Error: {error}\n")
    print("All error raising tests completed!")


def main() -> None:
    test_plant_checks()


if __name__ == "__main__":
    main()
