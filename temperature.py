"""Convert temperatures between Celsius and Fahrenheit."""

import argparse


def celsius_to_fahrenheit(value: float) -> float:
    return value * 1.8 + 32


def fahrenheit_to_celsius(value: float) -> float:
    return (value - 32) / 1.8


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", type=float, help="temperature to convert")
    parser.add_argument("direction", choices=("c2f", "f2c"))
    args = parser.parse_args()

    if args.direction == "c2f":
        result = celsius_to_fahrenheit(args.value)
    else:
        result = fahrenheit_to_celsius(args.value)

    print(int(result) if result.is_integer() else result)


if __name__ == "__main__":
    main()
