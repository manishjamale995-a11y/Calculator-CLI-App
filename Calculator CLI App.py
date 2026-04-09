import math
import sys
from datetime import datetime

HISTORY_FILE = "calc_history.txt"


class Calculator:
    def __init__(self):
        self.history = []

    def evaluate_expression(self, expression: str):
        """Safely evaluate a math expression"""
        try:
            # Allowed functions
            allowed_names = {
                "sqrt": math.sqrt,
                "pow": pow,
                "abs": abs,
                "round": round
            }

            result = eval(expression, {"__builtins__": None}, allowed_names)
            return result
        except ZeroDivisionError:
            return "Error: Division by zero"
        except Exception:
            return "Error: Invalid expression"

    def add_to_history(self, expression, result):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = f"[{timestamp}] {expression} = {result}"
        self.history.append(record)

    def show_history(self):
        if not self.history:
            print("\nNo history yet.")
            return
        print("\n=== Calculation History ===")
        for item in self.history:
            print(item)

    def save_history(self):
        try:
            with open(HISTORY_FILE, "a") as f:
                for item in self.history:
                    f.write(item + "\n")
            print(f"\nHistory saved to {HISTORY_FILE}")
        except Exception as e:
            print("Error saving history:", e)


def display_menu():
    print("\n" + "=" * 40)
    print("      🔢 PRO CALCULATOR CLI")
    print("=" * 40)
    print("1. Calculate Expression")
    print("2. Show History")
    print("3. Save History to File")
    print("4. Clear History")
    print("5. Exit")
    print("=" * 40)


def main():
    calc = Calculator()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            expr = input("\nEnter expression (e.g. 5 + 3 * 2): ")
            result = calc.evaluate_expression(expr)
            print("Result:", result)
            calc.add_to_history(expr, result)

        elif choice == "2":
            calc.show_history()

        elif choice == "3":
            calc.save_history()

        elif choice == "4":
            calc.history.clear()
            print("\nHistory cleared.")

        elif choice == "5":
            print("\nExiting... Thank you!")
            sys.exit()

        else:
            print("\nInvalid choice! Try again.")


if __name__ == "__main__":
    main()