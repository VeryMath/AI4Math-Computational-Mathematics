import argparse
from fractions import Fraction
import json
from math import isqrt


def enclose(value, digits):
    if not isinstance(value, Fraction) or value <= 0:
        raise ValueError("require a strictly positive rational radicand")
    if type(digits) is not int or not 0 <= digits <= 1000:
        raise ValueError("digits must be an integer from 0 to 1000")
    scale = 10**digits
    scaled = value * scale**2
    floor = isqrt(scaled.numerator // scaled.denominator)
    upper = floor if floor**2 == scaled else floor + 1
    # 当网格下端为零时，用 q/(1+q) 给出严格为正的下界。
    left = f"{floor}/{scale}" if floor else str(value / (1 + value))
    return {"left": left, "right": f"{upper}/{scale}"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Construct a positive square-root enclosure.")
    parser.add_argument("value", type=Fraction)
    parser.add_argument("--digits", type=int, required=True)
    args = parser.parse_args()
    print(json.dumps(enclose(args.value, args.digits), indent=2))
