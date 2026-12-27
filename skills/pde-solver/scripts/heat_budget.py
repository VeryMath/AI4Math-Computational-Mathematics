import argparse
from fractions import Fraction
import json
from math import log2

import mpmath
import numpy as np
from scipy.linalg import solve_banded


def modal_reference(n, steps, sweeps, diffusivity, final_time):
    context = mpmath.mp.clone()
    context.dps = 60
    kappa = context.mpf(diffusivity.numerator) / diffusivity.denominator
    time = context.mpf(final_time.numerator) / final_time.denominator
    angle = context.pi / n
    mu = kappa * n**2 * time / steps
    eigenvalue = 4 * n**2 * context.sin(angle / 2) ** 2
    gain = 1 / (1 + kappa * eigenvalue * time / steps)
    beta = 2 * mu * context.cos(angle) / (1 + 2 * mu)
    # 直接求有限次迭代与精确时间步的差，避免两个接近的数相减。
    relative = (kappa * eigenvalue * time / steps) * beta**sweeps
    iteration_error = gain**steps * context.expm1(steps * context.log1p(relative))
    return (
        context.exp(-context.pi**2 * time),
        context.exp(-kappa * context.pi**2 * time),
        context.exp(-kappa * eigenvalue * time),
        gain**steps,
        iteration_error,
    )


def direct_solution(initial, mu, steps):
    bands = np.zeros((3, len(initial) - 2))
    bands[0, 1:] = -mu
    bands[1] = 1 + 2 * mu
    bands[2, :-1] = -mu
    interior = initial[1:-1].copy()
    for _ in range(steps):
        interior = solve_banded((1, 1), bands, interior)
    return interior[len(interior) // 2]


def jacobi(initial, mu, steps, sweeps, dtype):
    state = initial.astype(dtype)
    coefficient = dtype(mu)
    diagonal = dtype(1) + dtype(2) * coefficient
    residual_max = 0.0
    for _ in range(steps):
        previous = state.copy()
        for _ in range(sweeps):
            state[1:-1] = (previous[1:-1] + coefficient * (state[:-2] + state[2:])) / diagonal
        # 用同一组双精度系数复查每个时间步的离散方程。
        value = state.astype(np.float64)
        residual = ((1 + 2 * mu) * value[1:-1] - mu * (value[:-2] + value[2:])
                    - previous[1:-1].astype(np.float64))
        residual_max = max(residual_max, float(np.max(np.abs(residual))))
    mismatch = float(np.max(np.abs(state[[0, -1]])))
    if not np.isfinite(state).all() or mismatch:
        raise ArithmeticError("invalid state or boundary value")
    return float(state[len(state) // 2]), residual_max, mismatch


def heat_case(n, steps, sweeps, diffusivity=Fraction(1), final_time=Fraction(1, 10)):
    if any(type(v) is not int or v <= 0 for v in (n, steps, sweeps)) or n % 2 or n < 4:
        raise ValueError("use even n>=4, positive step and sweep counts")
    if any(type(v) not in (Fraction, int) or v <= 0 for v in (diffusivity, final_time)):
        raise ValueError("diffusivity and final time must be positive rationals")
    target, model, space, time, iteration = modal_reference(n, steps, sweeps, diffusivity, final_time)
    initial = np.sin(np.pi * np.arange(n + 1) / n)
    initial[[0, -1]] = 0
    mu = float(Fraction(diffusivity) * n**2 * final_time / steps)
    if not np.isfinite(mu) or mu <= 0:
        raise ValueError("nonrepresentable diffusion number")
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        direct = float(direct_solution(initial, mu, steps))
        single, residual32, boundary32 = jacobi(initial, mu, steps, sweeps, np.float32)
        double, residual64, boundary64 = jacobi(initial, mu, steps, sweeps, np.float64)
    return {
        "n": n, "steps": steps, "sweeps": sweeps, "diffusivity": str(diffusivity),
        "h": str(Fraction(1, n)), "dt": str(Fraction(final_time) / steps),
        "target_center": float(target), "computed_center64": double,
        "model_change": float(model - target),
        "space_error": float(space - model),
        "time_error": float(time - space),
        "iteration_error": float(iteration),
        "arithmetic_gap32": float(single - time - iteration),
        "arithmetic_gap64": float(double - time - iteration),
        "total_error64": float(double - target),
        "banded_solve_gap64": float(direct - time),
        "max_step_residual32": residual32,
        "max_step_residual64": residual64,
        "boundary_error": max(boundary32, boundary64),
    }


def study():
    mesh = [heat_case(n, 40, 96) for n in (8, 16, 32)]
    times = [heat_case(16, steps, 96) for steps in (20, 40, 80)]
    sweeps = [heat_case(16, 40, count) for count in (1, 4, 16, 96)]
    return {
        "mesh": mesh,
        "space_orders": [log2(a["space_error"] / b["space_error"]) for a, b in zip(mesh, mesh[1:])],
        "time_steps": times,
        "time_orders": [log2(a["time_error"] / b["time_error"]) for a, b in zip(times, times[1:])],
        "jacobi": sweeps,
        "changed_diffusivity": heat_case(16, 40, 96, Fraction(101, 100)),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compare heat-equation errors at x=1/2.")
    parser.add_argument("--case", nargs=3, type=int, metavar=("INTERVALS", "STEPS", "SWEEPS"))
    parser.add_argument("--diffusivity", type=Fraction)
    args = parser.parse_args()
    if args.case is None:
        if args.diffusivity is not None:
            parser.error("--diffusivity requires --case")
        result = study()
    else:
        kappa = args.diffusivity if args.diffusivity is not None else Fraction(1)
        result = heat_case(*args.case, diffusivity=kappa)
    print(json.dumps(result, indent=2, allow_nan=False))
