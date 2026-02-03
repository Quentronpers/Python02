
def water_plants(plant_list: list) -> None:
    allowed_plant = {"tomato": True, "lettuce": True, "carrots": True}
    print("Opening watering system")
    try:
        for plant in plant_list:
            _ = allowed_plant[plant]
            print(f"Watering {plant}")
    except KeyError:
        print("Error: Cannot water None - invalid plant!")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    print("Testing normal watering...")
    plant_list = ["tomato", "lettuce", "carrots"]
    water_plants(plant_list)
    print("Watering completed successfully!\n")
    print("Testing with error...")
    plant_list = ["tomato", "cabbage", "carrots"]
    water_plants(plant_list)
    print("\nCleanup always happens, even with errors!")


def main() -> None:
    test_watering_system()


if __name__ == "__main__":
    main()
