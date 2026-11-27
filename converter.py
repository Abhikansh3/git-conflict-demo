"""Simple temperature converter CLI."""
import sys


def convert(value, unit):
    """Convert a Celsius value to the given unit."""
    unit = unit.upper()
    if unit == "F":
        return value * 9 / 5 + 32
<<<<<<< HEAD
    if unit == "K":
        return value + 273.15
=======
    if unit == "R":
        return (value + 273.15) * 9 / 5
>>>>>>> feature/rankine
    raise ValueError(f"Unsupported unit: {unit}")


def main():
    if len(sys.argv) != 3:
        print("Usage: python converter.py <celsius> <unit>")
        sys.exit(1)
    print(convert(float(sys.argv[1]), sys.argv[2]))


if __name__ == "__main__":
    main()
