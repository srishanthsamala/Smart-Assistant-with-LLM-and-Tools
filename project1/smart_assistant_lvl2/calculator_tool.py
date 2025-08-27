import re

def calculate(expression: str) -> float:
    expr = expression.lower()

    numbers = list(map(int, re.findall(r"\d+", expr)))

    if "add" in expr or "plus" in expr or "sum" in expr:
        return sum(numbers)
    elif "subtract" in expr or "minus" in expr or "difference" in expr:
        return numbers[0] - numbers[1]
    elif "multiply" in expr or "times" in expr or "product" in expr:
        return numbers[0] * numbers[1]
    elif "divide" in expr or "divided" in expr:
        return numbers[0] / numbers[1]
    else:
        raise ValueError("Unsupported operation")
