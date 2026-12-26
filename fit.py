import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import root

z, w = roots_legendre(160)
x = []
p = []
for a, b in [(0, 0.2), (0.2, 1), (1, 4), (4, 16), (16, 64), (64, 90)]:
    x.extend((a + b) / 2 + z * (b - a) / 2)
    p.extend((b - a) / 2 * w)
x = np.array(x)[:, None]
p = np.array(p) * 2 * np.exp(-2 * x[:, 0])


def f(v, grad=True):
    m = len(v) // 2 + 1
    s = np.exp(v[:m])
    r = np.exp(np.r_[0, v[m:]])
    y = x * s
    E = np.exp(-y)
    g = (1 + y / 2) * E
    a = (-2 * np.expm1(-y) - y * E / 2) / s**2
    A = a @ r
    G = g @ r
    J = A / G
    dg = -x * (1 + y) / 2 * E
    da = x * (1.5 + y / 2) * E / s**2 - 2 * a / s
    if not grad:
        return p @ J - 1
    return np.r_[
        ((p / G) @ (da - J[:, None] * dg)) * r * s,
        ((p / G) @ (a - J[:, None] * g) * r)[1:],
    ]


s = np.array([1.27196847])
r = np.array([])
if __name__ == "__main__":
    for m in range(1, 5):
        s0 = np.r_[s * (1 - 0.12 / (m - 1)), s[-1] * 1.9] if m > 1 else s
        r0 = np.r_[r, 1.5 / s0[-1] ** 2] if m > 1 else r
        ans = root(
            f,
            np.log(np.r_[s0, r0]),
            method="lm",
            options={"ftol": 1.0e-15, "xtol": 1.0e-14, "maxiter": 5000},
        )
        s = np.exp(ans.x[:m])
        r = np.exp(ans.x[m:])
        print(m, f(ans.x, False), max(abs(ans.fun)), s, r, flush=True)
