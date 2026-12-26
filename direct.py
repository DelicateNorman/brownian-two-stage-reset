"""Floating-point checks of the hitting-time formula and symmetric loss."""

import json, numpy as np
from scipy.integrate import quad_vec
from scipy.special import roots_legendre
from math import exp, sqrt, pi


def hitting(x, s):
    def func(u):
        v = (s * x / (2 * u)) ** 2
        z = exp(-v)
        return (
            2
            / sqrt(pi)
            * exp(-u * u)
            * np.array([(1 + v) * z, (2 - (2 + v) * z) / s**2])
        )

    return quad_vec(func, 0, np.inf, epsabs=1e-14, epsrel=1e-13)[0]


def loss(s, w, n):
    u, v = roots_legendre(n)
    a = np.array([0, 0.25, 1, 4, 16, 48, 120])
    t = ((a[1:, None] + a[:-1, None]) / 2 + np.diff(a)[:, None] * u / 2).ravel()
    r = (np.diff(a)[:, None] * v / 2).ravel()

    def q(z):
        return sum(b * (1 + z * p / 2) * np.exp((1 - p) * z) for p, b in zip(s, w))

    x = t[:, None]
    # Off-diagonal half-plane x<=y with y=x+t.
    a, b = q(x), q(x + t)
    return 2 * r @ (x * np.exp(-2 * x - t) * ((a - b) ** 2 / (a * b))) @ r


if __name__ == "__main__":
    err = 0
    for x in [0.03, 0.2, 1.0, 4.0, 12.0]:
        for s in [0.95, 1.0, 2.0, 6.4]:
            u = x * s
            g = (1 + u / 2) * exp(-u)
            a = (2 - (2 + u / 2) * exp(-u)) / s**2
            err = max(err, *abs(hitting(x, s) - [g, a]))
    assert err < 2e-13
    print("Free hitting law matched 20 cases within absolute 2e-13.")
    trials = json.load(open("trial.json"))
    trials["1"] = [[127196848.29846116, 10**8]]
    for m, gap in enumerate(
        [
            0.004722573692015113,
            5.939910811741404e-5,
            1.464522593327840e-6,
            5.474384172282789e-8,
        ],
        1,
    ):
        s, w = np.array(trials[str(m)]).T / 1.0e8
        for n in (32, 64):
            val = loss(s, w, n)
            assert abs(val / gap - 1) < 2e-10, (m, n, val)
    print("Symmetric loss matched four gaps at both orders within relative 2e-10.")
