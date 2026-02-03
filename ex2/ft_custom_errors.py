
class GardenError(Exception):
    """Base class for all garden-related exceptions."""
    pass


class PlantError(GardenError):
    """Exception raised for issues related to plants (e.g., wilting)."""
    pass


class WaterError(GardenError):
    """Exception raised for issues related to water (e.g., empty tank)."""
    pass


def garden_operations(action: str) -> None:
    """
    Performs garden operations that may raise custom exceptions.

    Args:
        action (str): The operation to perform ('plant' or 'water').

    Raises:
        PlantError: If action is 'plant'.
        WaterError: If action is 'water'.
    """
    if action == "plant":
        raise PlantError("The tomato plant is wilting!")
    elif action == "water":
        raise WaterError("Not enough water in the tank!")
    else:
        return


def test_error_types() -> None:
    """
    Tests the implementation and catching of custom exception types.

    Demonstrates inheritance by catching specific errors (PlantError)
    and general errors (GardenError).
    """
    print("=== Custom Garden Error Types Demo ===\n")
    print("Testing PlantError...")
    try:
        garden_operations("plant")
    except PlantError as error:
        print(f"Caught PlantError: {error}\n")
    print("Testing WaterError...")
    try:
        garden_operations("water")
    except WaterError as error:
        print(f"Caught WaterError: {error}\n")
    print("Testing catching all garden errors...")
    error_list = ["plant", "water"]
    for scenario in error_list:
        try:
            garden_operations(scenario)
        except GardenError as error:
            print(f"Caught a garden error: {error}")
    print("\nAll custom error types work correctly!")


def main() -> None:
    test_error_types()


if __name__ == "__main__":
    main()
