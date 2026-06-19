"""Unit converter module."""
from modules.utils import clear_screen, pause, print_header, get_menu_choice, get_float


class UnitConverter:
    def menu(self):
        while True:
            clear_screen(); print_header("UNIT CONVERTER")
            print("1. Length")
            print("2. Weight")
            print("3. Temperature")
            print("4. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-4): ", 1, 4)
            if choice == 1: self.length()
            elif choice == 2: self.weight()
            elif choice == 3: self.temperature()
            else: break

    def length(self):
        clear_screen(); print_header("LENGTH CONVERTER")
        print("1. Meters to Kilometers")
        print("2. Kilometers to Meters")
        print("3. Meters to Feet")
        print("4. Feet to Meters")
        choice = get_menu_choice("Choose (1-4): ", 1, 4)
        value = get_float("Enter value: ")
        factors = {1: (value/1000, "km"), 2: (value*1000, "m"), 3: (value*3.28084, "ft"), 4: (value/3.28084, "m")}
        result, unit = factors[choice]
        print(f"Result: {result:.4f} {unit}")
        pause()

    def weight(self):
        clear_screen(); print_header("WEIGHT CONVERTER")
        print("1. Kilograms to Grams")
        print("2. Grams to Kilograms")
        print("3. Kilograms to Pounds")
        print("4. Pounds to Kilograms")
        choice = get_menu_choice("Choose (1-4): ", 1, 4)
        value = get_float("Enter value: ")
        factors = {1: (value*1000, "g"), 2: (value/1000, "kg"), 3: (value*2.20462, "lb"), 4: (value/2.20462, "kg")}
        result, unit = factors[choice]
        print(f"Result: {result:.4f} {unit}")
        pause()

    def temperature(self):
        clear_screen(); print_header("TEMPERATURE CONVERTER")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        choice = get_menu_choice("Choose (1-4): ", 1, 4)
        value = get_float("Enter value: ")
        if choice == 1: result, unit = (value * 9/5) + 32, "°F"
        elif choice == 2: result, unit = (value - 32) * 5/9, "°C"
        elif choice == 3: result, unit = value + 273.15, "K"
        else: result, unit = value - 273.15, "°C"
        print(f"Result: {result:.4f} {unit}")
        pause()
