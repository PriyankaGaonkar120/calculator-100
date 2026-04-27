import math


class ScientificCalculator:
    def __init__(self):
        self.history = []

    # Basic Operations
    def add(self, a, b):
        return self._record(a, b, '+', a + b)

    def subtract(self, a, b):
        return self._record(a, b, '-', a - b)

    def multiply(self, a, b):
        return self._record(a, b, '*', a * b)

    def divide(self, a, b):
        if b == 0:
            return "Error! Division by zero."
        return self._record(a, b, '/', a / b)

    def power(self, a, b):
        return self._record(a, b, '^', a ** b)

    # Scientific Operations
    def square_root(self, a):
        if a < 0:
            return "Error! Negative number."
        result = math.sqrt(a)
        self.history.append(f"sqrt({a}) = {result}")
        return result

    def logarithm(self, a):
        if a <= 0:
            return "Error! Invalid input for log."
        result = math.log10(a)
        self.history.append(f"log10({a}) = {result}")
        return result

    def sine(self, a):
        result = math.sin(math.radians(a))
        self.history.append(f"sin({a}) = {result}")
        return result

    def cosine(self, a):
        result = math.cos(math.radians(a))
        self.history.append(f"cos({a}) = {result}")
        return result

    def tangent(self, a):
        result = math.tan(math.radians(a))
        self.history.append(f"tan({a}) = {result}")
        return result

    # Utility Methods
    def show_history(self):
        if not self.history:
            print("No calculations yet.")
            return

        print("\n=== Calculation History ===")
        for record in self.history:
            print(record)

    def _record(self, a, b, op, result):
        record = f"{a} {op} {b} = {result}"
        self.history.append(record)
        return result


class ScientificCalculatorApp:
    def __init__(self):
        self.calc = ScientificCalculator()

    def display_menu(self):
        print("\n=== Scientific Calculator Menu ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm (base 10)")
        print("8. Sine (degrees)")
        print("9. Cosine (degrees)")
        print("10. Tangent (degrees)")
        print("11. Show History")
        print("12. Exit")

    def run(self):
        print("=== OOP Scientific Calculator (Level 6) ===")

        while True:
            self.display_menu()
            choice = input("Enter choice: ")

            if choice == '12':
                print("Exiting calculator. Goodbye!")
                break

            if choice == '11':
                self.calc.show_history()
                continue

            try:
                if choice in ['6', '7', '8', '9', '10']:
                    num = float(input("Enter number: "))
                    result = self.perform_single_operation(choice, num)
                else:
                    num1 = float(input("Enter first number: "))
                    num2 = float(input("Enter second number: "))
                    result = self.perform_double_operation(choice, num1, num2)

                print("Result:", result)

            except ValueError:
                print("Invalid input. Please enter numeric values.")

    def perform_double_operation(self, choice, a, b):
        operations = {
            '1': self.calc.add,
            '2': self.calc.subtract,
            '3': self.calc.multiply,
            '4': self.calc.divide,
            '5': self.calc.power
        }
        return operations.get(choice, lambda x, y: "Invalid choice")(a, b)

    def perform_single_operation(self, choice, a):
        operations = {
            '6': self.calc.square_root,
            '7': self.calc.logarithm,
            '8': self.calc.sine,
            '9': self.calc.cosine,
            '10': self.calc.tangent
        }
        return operations.get(choice, lambda x: "Invalid choice")(a)


if __name__ == "__main__":
    app = ScientificCalculatorApp()
    app.run()
