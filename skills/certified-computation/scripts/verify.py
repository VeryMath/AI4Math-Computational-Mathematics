import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def rational(value):
    if not isinstance(value, str):
        raise TypeError("use strings for exact rational numbers")
    return Fraction(value)


def evaluate(coefficients, x):
    result = Fraction(0)
    for coefficient in coefficients:
        result = result * x + coefficient
    return result


def derivative_range(coefficients, left, right):
    # 用有理区间做 Horner 计算。四个端点乘积同时涵盖正负区间。
    lower = upper = Fraction(0)
    degree = len(coefficients) - 1
    for i, coefficient in enumerate(coefficients[:-1]):
        products = (lower * left, lower * right, upper * left, upper * right)
        term = (degree - i) * coefficient
        lower, upper = min(products) + term, max(products) + term
    return lower, upper


def verify(statement, certificate):
    if not isinstance(statement, dict) or set(statement) != {"coefficients", "domain", "max_width"}:
        raise ValueError("statement must contain coefficients, domain and max_width")
    if not isinstance(certificate, dict) or set(certificate) != {"left", "right"}:
        raise ValueError("certificate must contain only left and right")
    if not isinstance(statement["coefficients"], list) or not isinstance(statement["domain"], list):
        raise TypeError("coefficients and domain must be lists")
    coefficients = [rational(x) for x in statement["coefficients"]]
    if len(coefficients) < 2 or coefficients[0] == 0:
        raise ValueError("provide a nonconstant polynomial in descending degree with leading term")
    start, end = map(rational, statement["domain"])
    maximum = rational(statement["max_width"])
    left, right = rational(certificate["left"]), rational(certificate["right"])
    if not start <= left <= right <= end:
        raise ValueError("interval reversed or outside the required domain")
    if maximum < 0 or right - left > maximum:
        raise ValueError("width exceeds the requested bound")
    f_left, f_right = evaluate(coefficients, left), evaluate(coefficients, right)
    if f_left * f_right > 0:
        raise ValueError("endpoint signs do not certify existence")
    lower, upper = derivative_range(coefficients, left, right)
    if lower <= 0 <= upper:
        raise ValueError("derivative enclosure includes zero, uniqueness remains unverified")
    return {
        "verified": "exactly one real root in the supplied closed interval",
        "interval": [str(left), str(right)],
        "width": str(right - left),
        "endpoint_values": [str(f_left), str(f_right)],
        "derivative_enclosure": [str(lower), str(upper)],
        "midpoint": str((left + right) / 2),
        "absolute_error_at_most": str((right - left) / 2),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify a rational polynomial root enclosure.")
    parser.add_argument("statement", type=Path)
    parser.add_argument("certificate", help="JSON path, or - for stdin")
    args = parser.parse_args()
    expected = json.loads(args.statement.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    data = sys.stdin.read() if args.certificate == "-" else Path(args.certificate).read_text(encoding="utf-8")
    supplied = json.loads(data, object_pairs_hook=unique_fields)
    print(json.dumps(verify(expected, supplied), indent=2))
