
"""
====================================================
       ARCHITECTURE SCALE CALCULATOR
====================================================

A technical drawing conversion tool.

Features:
- Multiple architectural scales
- Metric unit conversion
- Real-to-drawing conversion
- Drawing-to-real conversion
- Batch calculations
- Measurement validation

Version: 2.0
Language: Python 3
"""

from dataclasses import dataclass
from datetime import datetime


SCALES = [10, 20, 25, 50, 100, 200, 500]

UNITS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0
}


@dataclass
class Calculation:
    original_value: float
    original_unit: str
    result: float
    result_unit: str
    scale: int
    operation: str


class ArchitectureCalculator:

    def __init__(self):
        self.history = []

    @staticmethod
    def validate_measurement(value, unit):
        if value < 0:
            raise ValueError("Measurement cannot be negative.")

        if unit not in UNITS:
            raise ValueError("Unsupported measurement unit.")

    @staticmethod
    def convert_unit(value, from_unit, to_unit):
        if from_unit not in UNITS or to_unit not in UNITS:
            raise ValueError("Invalid unit.")

        meters = value * UNITS[from_unit]
        return meters / UNITS[to_unit]

    def real_to_drawing(
        self, value, unit, scale, output_unit="mm"
    ):
        self.validate_measurement(value, unit)

        if scale not in SCALES:
            raise ValueError("Unsupported architectural scale.")

        real_in_meters = value * UNITS[unit]
        drawing_in_meters = real_in_meters / scale
        result = drawing_in_meters / UNITS[output_unit]

        calculation = Calculation(
            value, unit, result, output_unit,
            scale, "Real to Drawing"
        )

        self.history.append(calculation)
        return calculation

    def drawing_to_real(
        self, value, unit, scale, output_unit="m"
    ):
        self.validate_measurement(value, unit)

        if scale not in SCALES:
            raise ValueError("Unsupported architectural scale.")

        drawing_in_meters = value * UNITS[unit]
        real_in_meters = drawing_in_meters * scale
        result = real_in_meters / UNITS[output_unit]

        calculation = Calculation(
            value, unit, result, output_unit,
            scale, "Drawing to Real"
        )

        self.history.append(calculation)
        return calculation

    def show_history(self):
        print("\n========== CALCULATION HISTORY ==========")

        if not self.history:
            print("No calculations yet.")
            return

        for index, item in enumerate(self.history, 1):
            print(
                f"{index}. {item.operation}: "
                f"{item.original_value} {item.original_unit} "
                f"-> {item.result:.3f} {item.result_unit} "
                f"(1:{item.scale})"
            )

    @staticmethod
    def show_scales():
        print("\nAVAILABLE ARCHITECTURAL SCALES")
        for scale in SCALES:
            print(f"  1:{scale}")

    def run(self):
        while True:
            print("\n" + "=" * 48)
            print("       ARCHITECTURE SCALE CALCULATOR")
            print("=" * 48)
            print("1. Real size -> Drawing size")
            print("2. Drawing size -> Real size")
            print("3. View calculation history")
            print("4. Available scales")
            print("5. Exit")

            choice = input("\nSelect an option: ").strip()

            if choice == "5":
                print("Thank you for using the calculator.")
                break

            if choice == "3":
                self.show_history()
                continue

            if choice == "4":
                self.show_scales()
                continue

            if choice not in ("1", "2"):
                print("Invalid menu selection.")
                continue

            try:
                value = float(input("Enter measurement: "))
                unit = input("Enter unit (mm/cm/m): ").strip().lower()
                scale = int(input("Enter scale denominator: "))

                if choice == "1":
                    result_unit = input(
                        "Drawing output unit (mm/cm/m): "
                    ).strip().lower()

                    result = self.real_to_drawing(
                        value, unit, scale, result_unit
                    )

                else:
                    result_unit = input(
                        "Real output unit (mm/cm/m): "
                    ).strip().lower()

                    result = self.drawing_to_real(
                        value, unit, scale, result_unit
                    )

                print("\n" + "-" * 48)
                print("CALCULATION RESULT")
                print("-" * 48)
                print(f"Operation : {result.operation}")
                print(f"Scale     : 1:{result.scale}")
                print(
                    f"Input     : {result.original_value} "
                    f"{result.original_unit}"
                )
                print(
                    f"Result    : {result.result:.3f} "
                    f"{result.result_unit}"
                )
                print("-" * 48)

            except ValueError as error:
                print(f"\nInput error: {error}")

            except Exception as error:
                print(f"\nUnexpected error: {error}")


if __name__ == "__main__":
    calculator = ArchitectureCalculator()
    calculator.run()
