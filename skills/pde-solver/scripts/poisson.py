import numpy as np
from scipy.sparse import diags, kronsum
from scipy.sparse.linalg import spsolve


def poisson(n, source, boundary):
    if not isinstance(n, int) or n < 2:
        raise ValueError("Use at least two intervals per axis")
    grid = np.linspace(0, 1, n+1)
    x, y = np.meshgrid(grid, grid)
    u = np.zeros_like(x)
    edge = (x == 0) | (x == 1) | (y == 0) | (y == 1)
    u[edge] = boundary(x[edge], y[edge])
    inner = np.s_[1:-1, 1:-1]
    rhs = np.zeros_like(x[inner])
    rhs[:] = source(x[inner], y[inner])
    if not (np.isfinite(u).all() and np.isfinite(rhs).all()):
        raise ValueError("Nonfinite data")
    # 把四条边的已知值移到右端，角点不进入五点差分。
    rhs[0] += n*n*u[0, 1:-1]
    rhs[-1] += n*n*u[-1, 1:-1]
    rhs[:, 0] += n*n*u[1:-1, 0]
    rhs[:, -1] += n*n*u[1:-1, -1]
    t = diags([-1., 2., -1.], [-1, 0, 1], shape=(n-1, n-1))
    operator = n*n*kronsum(t, t, format="csr")
    u[inner] = spsolve(operator, rhs.ravel()).reshape(rhs.shape)
    residual = np.max(np.abs(operator @ u[inner].ravel() - rhs.ravel()))
    return x, y, u, residual


def affine(x, y):
    return x+y


def mode(x, y):
    return np.sin(np.pi*x)*np.sin(np.pi*y)


if __name__ == "__main__":
    errors = []
    for n in [8, 16, 32, 64]:
        x, y, u, residual = poisson(n, lambda x, y: 2*np.pi**2*mode(x,y), affine)
        errors.append(np.max(abs(u-affine(x,y)-mode(x,y))))
        assert residual < 1e-9
        print(n, residual, errors[-1])
    orders = np.log2(np.array(errors[:-1])/errors[1:])
    print("orders", orders)
    assert np.all(abs(orders-2) < 0.03)
    x, y, u, _ = poisson(12, lambda x, y: 0, affine)
    np.testing.assert_allclose(u, x+y, atol=1e-12, rtol=0)
