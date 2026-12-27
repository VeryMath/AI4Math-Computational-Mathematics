import argparse
from fractions import Fraction
import json

import numpy as np


def stored(value):
    return Fraction.from_float(float(value))


def distance(left, right):
    return max(abs(x - y) for x, y in zip(left, right))


def exact_solution(last, rhs):
    second = (rhs - 2) / (last - 1)
    return 2 - second, second


def residual(last, rhs, x):
    return max(abs(x[0] + x[1] - 2), abs(x[0] + last * x[1] - rhs))


def iteration_trace(last, rhs, exact, counts, dtype):
    # 从零开始，精确分数和浮点计算使用相同的已存储输入。
    x, y = Fraction(0), Fraction(0)
    u, v = dtype(0), dtype(0)
    diagonal, second = dtype(last), dtype(rhs)
    trace = []
    for step in range(1, max(counts) + 1):
        x, y = 2 - y, (rhs - x) / last
        u, v = dtype(2) - v, (second - u) / diagonal
        if step in counts:
            computed = (stored(u), stored(v))
            trace.append({
                "steps": step,
                "iteration_error_inf": float(distance((x, y), exact)),
                "arithmetic_gap_inf": float(distance(computed, (x, y))),
                "residual_inf": float(residual(last, rhs, computed)),
            })
    return trace


def compare(delta, eta, precision, rcond=1e-6, counts=(1, 4, 16, 128)):
    if type(delta) not in (int, Fraction) or type(eta) not in (int, Fraction) or delta <= 0:
        raise ValueError("use rational delta>0 and rational eta")
    if precision not in ("float32", "float64") or not 0 < rcond < 1:
        raise ValueError("expected float32 or float64 and a relative cutoff strictly between 0 and 1")
    if not counts or any(type(step) is not int or step <= 0 for step in counts):
        raise ValueError("positive integer iteration counts required")
    dtype = np.dtype(precision).type
    last = 1 + Fraction(delta)
    rhs = 2 + Fraction(delta) + Fraction(eta)
    target = exact_solution(last, rhs)
    # 替换为全一矩阵后，最小范数最小二乘解的两个分量相等。
    alternative = ((2 + rhs) / 4,) * 2
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        matrix = np.array([[1, 1], [1, last]], dtype=dtype)
        vector = np.array([2, rhs], dtype=dtype)
        a22, b2 = stored(matrix[1, 1]), stored(vector[1])
        answer = {
            "precision": precision, "delta": str(delta), "eta": str(eta),
            "target": [str(x) for x in target],
            "data_change_inf": float(distance(target, (1, 1))),
            "rank_one_alternative_gap_inf": float(distance(alternative, target)),
            "stored_delta": str(a22 - 1), "stored_rhs2": str(b2),
            "relative_cutoff": rcond,
        }
        if a22 == 1:
            answer["status"] = "stored_nonunique" if b2 == 2 else "stored_inconsistent"
            return answer
        exact = exact_solution(a22, b2)
        direct = tuple(map(stored, np.linalg.solve(matrix, vector)))
        norm_r = residual(a22, b2, direct)
        scale = (1 + a22) * max(map(abs, direct)) + max(2, abs(b2))
        # 单独在双精度中检查截断阈值，保持已存储的矩阵与右端不变。
        truncated, _, rank, singular = np.linalg.lstsq(matrix.astype(float), vector.astype(float), rcond=rcond)
        answer.update({
            "status": "stored_unique",
            "condition_2_estimate": float(singular[0] / singular[-1]),
            "representation_error_inf": float(distance(exact, target)),
            "direct_arithmetic_gap_inf": float(distance(direct, exact)),
            "direct_total_error_inf": float(distance(direct, target)),
            "direct_residual_inf": float(norm_r),
            "direct_backward_error_inf": float(norm_r / scale),
            "effective_rank": int(rank),
            "cutoff_solution_gap_inf": float(distance(tuple(map(stored, truncated)), exact)),
            "jacobi": iteration_trace(a22, b2, exact, counts, dtype),
        })
    return answer


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare perturbation, rank, iteration and storage effects.")
    parser.add_argument("--delta", type=Fraction, nargs="+", default=[Fraction(1, 10), Fraction(1, 10**5), Fraction(1, 10**8)])
    parser.add_argument("--eta", type=Fraction, nargs="+", default=[Fraction(0), Fraction(1, 10**8)])
    parser.add_argument("--rcond", type=float, default=1e-6)
    args = parser.parse_args()
    result = [compare(d, e, precision, args.rcond) for d in args.delta for e in args.eta
              for precision in ("float32", "float64")]
    print(json.dumps(result, indent=2, allow_nan=False))
