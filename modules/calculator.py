"""Calculator module: arithmetic, scientific operations, history."""
import math
from modules.utils import DATA_DIR, clear_screen, pause, print_header, get_menu_choice, get_float, read_json, write_json, now_string


class Calculator:
    def __init__(self):
        self.history_file = DATA_DIR / "calculator_history.json"
        self.history = read_json(self.history_file, [])

    def save_history(self):
        write_json(self.history_file, self.history)

    def add_history(self, expression, result):
        self.history.append({"expression": expression, "result": result, "time": now_string()})
        self.save_history()

    def menu(self):
        while True:
            clear_screen()
            print_header("CALCULATOR TOOL")
            print("1. Basic arithmetic")
            print("2. Scientific operations")
            print("3. View calculation history")
            print("4. Clear history")
            print("5. Back to Main Menu")
            choice = get_menu_choice("Enter choice (1-5): ", 1, 5)
            if choice == 1:
                self.basic_arithmetic()
            elif choice == 2:
                self.scientific_operations()
            elif choice == 3:
                self.view_history()
            elif choice == 4:
                self.history = []
                self.save_history()
                print("History cleared.")
                pause()
            else:
                break

    def basic_arithmetic(self):
        clear_screen(); print_header("BASIC ARITHMETIC")
        a = get_float("Enter first number: ")
        op = input("Enter operator (+, -, *, /, %, **): ").strip()
        b = get_float("Enter second number: ")
        try:
            if op == "+": result = a + b
            elif op == "-": result = a - b
            elif op == "*": result = a * b
            elif op == "/":
                if b == 0: raise ZeroDivisionError("Cannot divide by zero")
                result = a / b
            elif op == "%":
                if b == 0: raise ZeroDivisionError("Cannot modulo by zero")
                result = a % b
            elif op == "**": result = a ** b
            else:
                print("Unsupported operator."); pause(); return
            print(f"\nResult: {a} {op} {b} = {result}")
            self.add_history(f"{a} {op} {b}", result)
        except Exception as e:
            print(f"Error: {e}")
        pause()

    def scientific_operations(self):
        clear_screen(); print_header("SCIENTIFIC OPERATIONS")
        print("1. Square root")
        print("2. Power")
        print("3. Sine")
        print("4. Cosine")
        print("5. Tangent")
        print("6. Log base 10")
        print("7. Natural log")
        choice = get_menu_choice("Enter choice (1-7): ", 1, 7)
        try:
            if choice == 1:
                x = get_float("Number: ")
                if x < 0: raise ValueError("Square root requires a non-negative number")
                result, expr = math.sqrt(x), f"sqrt({x})"
            elif choice == 2:
                x = get_float("Base: "); y = get_float("Power: ")
                result, expr = x ** y, f"{x}^{y}"
            elif choice in (3, 4, 5):
                deg = get_float("Angle in degrees: ")
                rad = math.radians(deg)
                funcs = {3: (math.sin, "sin"), 4: (math.cos, "cos"), 5: (math.tan, "tan")}
                fn, name = funcs[choice]
                result, expr = fn(rad), f"{name}({deg}°)"
            elif choice == 6:
                x = get_float("Number: ")
                if x <= 0: raise ValueError("Log requires a positive number")
                result, expr = math.log10(x), f"log10({x})"
            else:
                x = get_float("Number: ")
                if x <= 0: raise ValueError("Natural log requires a positive number")
                result, expr = math.log(x), f"ln({x})"
            print(f"\nResult: {expr} = {result}")
            self.add_history(expr, result)
        except Exception as e:
            print(f"Error: {e}")
        pause()

    def view_history(self):
        clear_screen(); print_header("CALCULATION HISTORY")
        if not self.history:
            print("No calculations yet.")
        for item in self.history[-20:]:
            print(f"[{item['time']}] {item['expression']} = {item['result']}")
        pause()
