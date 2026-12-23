import numpy as np


def diagnose(a, b, rcond=None):
    if np.iscomplexobj(a) or np.iscomplexobj(b):
        raise ValueError("Expected real arrays")
    a, b = np.asarray(a, float), np.asarray(b, float)
    if a.ndim != 2 or not a.size or b.shape != (a.shape[0],):
        raise ValueError("Expected A[m,n], b[m]")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("Nonfinite input")
    if rcond is None:
        rcond = max(a.shape)*np.finfo(a.dtype).eps
    if not 0 <= rcond < 1:
        raise ValueError("Require 0 ≤ rcond < 1")
    u, s, vt = np.linalg.svd(a, full_matrices=False)
    keep = s > s[0]*rcond
    x = vt[keep].T @ ((u[:, keep].T @ b) / s[keep])
    r = a @ x - b
    norm = np.linalg.norm
    scale = s[0]*norm(x) + norm(b)
    return dict(x=x, singular_values=s, cutoff=rcond*s[0], rank=int(keep.sum()),
                condition=s[0]/s[-1] if s[-1] else np.inf,
                reconstruction=norm((u*s) @ vt - a),
                orthogonality=norm(u.T @ u - np.eye(len(s))),
                residual=norm(r), normal_residual=norm(a.T @ r),
                backward_error=norm(r)/scale if scale else 0.0)


if __name__ == "__main__":
    a = np.diag([1., 1e-10])
    first = diagnose(a, [1, 0])
    second = diagnose(a, [1, 1e-10])
    assert np.isclose(first["condition"], 1e10) and second["backward_error"] < 1e-15
    np.testing.assert_allclose(second["x"] - first["x"], [0, 1])
    assert diagnose(a, [1, 1e-10], 1e-8)["rank"] == 1
    singular = diagnose([[1, 1], [2, 2]], [2, 4])
    np.testing.assert_allclose(singular["x"], [1, 1])
    assert singular["rank"] == 1 and singular["normal_residual"] < 1e-12
    print(first, second, singular)
