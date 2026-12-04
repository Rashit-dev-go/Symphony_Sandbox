import argparse


def calculate(left: float, operator: str, right: float) -> float:
    if operator == "+":
        return left + right
    if operator == "-":
        return left - right
    if operator == "*":
        return left * right
    if operator == "/":
        if right == 0:
            raise ZeroDivisionError("Деление на ноль невозможно.")
        return left / right
    raise ValueError(f"Неизвестная операция: {operator}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Консольный калькулятор")
    parser.add_argument("left", type=float, help="первое число")
    parser.add_argument("operator", choices=("+", "-", "*", "/"), help="операция")
    parser.add_argument("right", type=float, help="второе число")
    args = parser.parse_args()

    try:
        result = calculate(args.left, args.operator, args.right)
    except ZeroDivisionError as error:
        parser.exit(1, f"Ошибка: {error}\n")

    print(result)


if __name__ == "__main__":
    main()
