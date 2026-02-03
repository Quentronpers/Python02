
class GardenError(Exception):
    """Base exception for all garden management errors."""
    pass


class PlantError(GardenError):
    """Exception raised for plant-specific issues (e.g., bad sunlight)."""
    pass


class WaterError(GardenError):
    """Exception raised for water-related issues (e.g., tank levels)."""
    pass


class GardenManager:
    """
    Manages a digital garden including adding plants, watering,
    and checking health.
    """
    def __init__(self) -> None:
        """Initialize the GardenManager with an empty list of plants."""
        self.plants: list[str] = []

    def add_plant(self, plant_name: str) -> None:
        """
        Adds a new plant to the garden.

        Args:
            plant_name (str): The name of the plant to add.

        Raises:
            PlantError: If the plant_name is empty.
        """
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")
        self.plants.append(plant_name)
        print(f"Added {plant_name} successfully")

    def water_plants(self) -> None:
        """
        Waters all plants currently in the garden.

        Iterates through the plant list. Ensures the watering system is
        closed (via finally block) even if an unexpected error occurs.
        """
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant} - success")
        except Exception as e:
            print(f"Error during watering: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, plant_name: str, water_level: int,
                           sunlight_hours: int) -> None:
        """
        Checks the health conditions of a specific plant.

        Args:
            plant_name (str): The name of the plant.
            water_level (int): The water level (must be 1-10).
            sunlight_hours (int): The sunlight hours (must be 2-12).

        Raises:
            WaterError: If water_level is out of bounds.
            PlantError: If sunlight_hours is out of bounds.
        """
        if int(water_level) > 10:
            raise WaterError(f"Water level {water_level} is too high (max 10)")
        elif int(water_level) < 1:
            raise WaterError(f"Water level {water_level} is too low (min 1)")
        elif int(sunlight_hours) > 12:
            raise PlantError(f"Sunlight hours {sunlight_hours} "
                             "is too high (max 12)")
        elif int(sunlight_hours) < 2:
            raise PlantError(f"Sunlight hours {sunlight_hours} "
                             "is too low (min 2)")
        else:
            print(f"{plant_name}: healthy (water: {water_level}, "
                  f"sun: {sunlight_hours})")

    def verify_tank_level(self, level: int) -> None:
        """
        Verifies if the main water tank has enough water.

        Args:
            level (int): The current level of the tank.

        Raises:
            WaterError: If the level is below the minimum required (10).
        """
        if level < 10:
            raise WaterError("Not enough water in tank")


def test_garden_management() -> None:
    """
    Integration test for the full Garden Management System.

    Demonstrates:
    1. Adding plants (valid and invalid).
    2. Watering plants with cleanup.
    3. Checking health with custom exceptions (WaterError, PlantError).
    4. Error recovery using the base GardenError.
    """
    manager = GardenManager()
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    plants_to_add = ["tomato", "lettuce", ""]
    for plant in plants_to_add:
        try:
            manager.add_plant(plant)
        except PlantError as e:
            print(f"Error adding plant: {e}")
    print("")
    print("Watering plants...")
    manager.water_plants()
    print("")
    print("Checking plant health...")
    try:
        manager.check_plant_health("tomato", 5, 8)
    except GardenError as e:
        print(f"Error checking tomato: {e}")
    try:
        manager.check_plant_health("lettuce", 15, 5)
    except GardenError as e:
        print(f"Error checking lettuce: {e}")
    print("")
    print("Testing error recovery...")
    try:
        manager.verify_tank_level(5)
    except GardenError as error:
        print(f"Caught GardenError: {error}")
        print("System recovered and continuing...")
    print("\nGarden management system test complete!")


def main() -> None:
    test_garden_management()


if __name__ == "__main__":
    main()
