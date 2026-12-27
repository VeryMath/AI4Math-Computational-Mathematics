import argparse
from fractions import Fraction
import json

import sympy as sp


def trajectory_check():
    a, b, x0, t = sp.symbols("a b x0 t", positive=True)
    r = sp.Symbol("r", nonnegative=True)
    x = x0 * sp.exp(-(a + r * b) * t)
    if sp.simplify(sp.diff(x, t) + (a + r * b) * x) != 0 or x.subs(t, 0) != x0:
        raise ArithmeticError("trajectory failed the balance law or initial condition")
    if sp.simplify(sp.diff(x, b) - r * sp.diff(x, a)) != 0:
        raise ArithmeticError("trajectory sensitivities disagree")
    return str(x)


def exact(value):
    if type(value) not in (int, Fraction):
        raise TypeError("use rational inputs")
    return sp.Rational(value)


def design(conditions, flux=False, rates=None, epsilon=None):
    r = [exact(value) for value in conditions]
    if not r or min(r) < 0:
        raise ValueError("require at least one nonnegative known condition")
    # 额外观测 ax 与同一时刻的非零 x 可以给出速率 a。
    if flux:
        r.append(sp.Integer(0))
    matrix = sp.Matrix([[1, value] for value in r])
    answer = {
        "trajectory": trajectory_check(),
        "rows": [[1, str(value)] for value in r],
        "last_row_is_flux_ratio": flux,
        "rank": matrix.rank(),
        "nullspace": [[str(x) for x in vector] for vector in matrix.nullspace()],
        "estimable": "a and b" if matrix.rank() == 2 else f"a + ({r[0]}) b",
    }
    if epsilon is not None:
        epsilon = exact(epsilon)
        if epsilon < 0:
            raise ValueError("rate error must be nonnegative")
    values = None
    if rates is not None:
        values = sp.Matrix([exact(value) for value in rates])
        if len(values) != len(r) or min(values) <= 0:
            raise ValueError("require one positive exact rate per row")
        if matrix.row_join(values).rank() != answer["rank"]:
            raise ValueError("exact rates are inconsistent with shared parameters")
    if answer["rank"] == 1:
        if values is not None:
            rate = values[0]
            if r[0] == 0:
                pairs = [(rate, rate), (rate, 2 * rate)]
            else:
                pairs = [(rate / 2, rate / (2 * r[0])), (rate / 3, 2 * rate / (3 * r[0]))]
            if any(matrix * sp.Matrix(pair) != values for pair in pairs):
                raise ArithmeticError("failed to construct an indistinguishable pair")
            answer["indistinguishable_pairs"] = [[str(x) for x in pair] for pair in pairs]
        return answer
    # 使用条件间距最大的一对观测，误差界只针对这两个速率的反演。
    rows = [r.index(min(r)), r.index(max(r))]
    pair = matrix.extract(rows, [0, 1])
    inverse = pair.inv()
    answer["inverse_row_indices"] = rows
    answer["determinant"] = str(pair.det())
    answer["inverse"] = [[str(x) for x in row] for row in inverse.tolist()]
    if epsilon is not None:
        answer["absolute_error_bounds_a_b"] = [
            str(sum(abs(x) for x in row) * epsilon) for row in inverse.tolist()
        ]
    if values is not None:
        params = inverse * values.extract(rows, [0])
        if min(params) <= 0:
            raise ValueError("recovered parameters violate a,b>0")
        if matrix * params != values:
            raise ArithmeticError("recovered parameters do not reproduce the rates")
        answer["a_b"] = [str(x) for x in params]
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Identify positive rates in x'=-(a+r b)x.")
    parser.add_argument("--conditions", nargs="+", type=Fraction, required=True)
    parser.add_argument("--flux", action="store_true", help="append an observation of ax/x with x>0")
    parser.add_argument("--rates", nargs="+", type=Fraction, help="exact rates in row order, flux last")
    parser.add_argument("--epsilon", type=Fraction, help="absolute error bound on each transformed rate")
    print(json.dumps(design(**vars(parser.parse_args())), indent=2))
