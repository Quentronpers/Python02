
class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self):
        self.plants = []

    def add_plant(self, plant_name):
        if not plant_name:
            raise ValueError("Plant name cannot be empty!")
        self.plants.append(plant_name)
        print(f"Added {plant_name} successfully")

    def water_plants(self):
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant} - success")
        except Exception as e:
            print(f"Error during watering: {e}")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self, plant_name, water_level, sunlight_hours):
        if int(water_level) > 10:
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
            print(f"{plant_name}: healthy (water: {water_level}, "
                  f"sun: {sunlight_hours})")

    def verify_tank_level(self, level):
        if level < 10:
            raise WaterError("Not enough water in tank")


def test_garden_management():
    manager = GardenManager()
    print("=== Garden Management System ===\n")
    print("Adding plants to garden...")
    plants_to_add = ["tomato", "lettuce", ""]
    for plant in plants_to_add:
        try:
            manager.add_plant(plant)
        except ValueError as e:
            print(f"Error adding plant: {e}")
    print("")
    print("Watering plants...")
    manager.water_plants()
    print("")
    print("Checking plant health...")
    try:
        manager.check_plant_health("tomato", 5, 8)
    except ValueError as e:
        print(f"Error checking tomato: {e}")
    try:
        manager.check_plant_health("lettuce", 15, 5)
    except ValueError as e:
        print(f"Error checking lettuce: {e}")
    print("")
    print("Testing error recovery...")
    try:
        manager.verify_tank_level(5)
    except GardenError as error:
        print(f"Caught GardenError: {error}")
        print("System recovered and continuing...")
    print("\nGarden management system test complete!")


def main():
    test_garden_management()


if __name__ == "__main__":
    main()
