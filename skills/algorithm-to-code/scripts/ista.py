import numpy as np


def ista(a, b, lam, step, budget, tol):
    if np.iscomplexobj(a) or np.iscomplexobj(b):
        raise ValueError("Real data required")
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if a.ndim != 2 or not a.size or b.shape != (a.shape[0],):
        raise ValueError("Expected a nonempty matrix and a matching vector")
    if not (np.isfinite(a).all() and np.isfinite(b).all() and np.isfinite([lam, step, tol]).all()):
        raise ValueError("Finite inputs required")
    if lam < 0 or step <= 0 or tol < 0 or budget < 1 or step * np.linalg.norm(a, 2)**2 > 1:
        raise ValueError("Require nonnegative penalty and tolerance, positive budget and 0 < h with hL ≤ 1")
    x = np.zeros(a.shape[1])
    trace = [x]
    for _ in range(budget):
        v = x - step * (a.T @ (a @ x - b))
        new = np.sign(v) * np.maximum(np.abs(v) - step * lam, 0)
        trace.append(new)
        if np.linalg.norm(new - x, np.inf) / step <= tol:
            return np.array(trace), "converged"
        x = new
    return np.array(trace), "budget"


if __name__ == "__main__":
    a, b = np.diag([1, 2]), np.array([3, -2])
    trace, status = ista(a, b, 1, 0.25, 100, 1e-10)
    np.testing.assert_array_equal(trace[1], [0.5, -0.75])
    x = trace[-1]
    np.testing.assert_allclose(x, [2, -0.75], atol=1e-10, rtol=0)
    np.testing.assert_allclose(a.T @ (a @ x - b) + np.sign(x), 0, atol=1e-10)
    assert status == "converged" and ista(a, b, 1, 0.25, 1, 1e-10)[1] == "budget"
    print(status, len(trace)-1, x)
