"""Rigorous enclosures of J-1. The integer pairs encode (sqrt(rate), weight) in units 1e-8."""

from flint import arb as R, acb as C, ctx
import json
from pathlib import Path
import sys

ctx.prec = 192
UNIT = 10**8
CAPS = {"2": "6e-5", "3": "1.5e-6", "4": "5.5e-8"}
FILE = Path(__file__).with_name("trial.json")


def require(ok):
    if not ok:
        raise ValueError("failed certificate check")


def unique(pairs):
    d = dict(pairs)
    require(len(d) == len(pairs))
    return d


def load(path=FILE):
    return json.loads(path.read_text(), object_pairs_hook=unique)


def single(s):
    p = 4 / s

    def B(t):
        return t.exp() * t.expint(1)

    u, v = B(p - 2), B(p)
    h = p * u - R(1) / 2 - p * v / 2
    dh = u + p * (u - 1 / (p - 2)) - v / 2 - p * (v - 1 / p) / 2
    return 2 * h / s**2 - 1, -2 * (2 * h + p * dh) / s**3


def bracket():
    a, b = R("1.27"), R("1.28")
    require(single(a)[1] < 0 < single(b)[1])
    for _ in range(100):
        m = (a + b) / 2
        d = single(m)[1]
        if d < 0:
            a = m
        elif d > 0:
            b = m
        else:
            raise ValueError("cannot certify derivative")
    t = a.union(b)
    e = single(t)[0]
    require(0 < e < R(".004723") and e.rad() < R("1e-28") and t.rad() < R("1e-30"))
    return t, e


def validate(d):
    require(type(d) == dict and d.keys() == CAPS.keys())
    for m, rows in d.items():
        require(type(rows) == list and len(rows) == int(m))
        for row in rows:
            require(type(row) == list and len(row) == 2)
            require(all(type(n) == int and 0 < n <= 10**9 for n in row))
        require(rows[0][1] == UNIT and rows[0][0] < 2 * UNIT)
        require(all(b[0] > a[0] for a, b in zip(rows, rows[1:])))


def enclose(rows):
    sw = [(R(s) / UNIT, R(w) / UNIT) for s, w in rows]
    t, r = sw[0]

    def integrand(z, analytic):
        A, G = C(0), C(0)
        for s, w in sw:
            y = s * z
            A += w * (2 - (2 + y / 2) * (-y).exp()) / s**2
            G += w * (1 + y / 2) * ((t - s) * z).exp()
        return 2 * ((t - 2) * z).exp() * A / G

    nodes = [0, 1, 2, 4, 8, 16, 32, 64, 96]
    result = C(-1)
    for a, b in zip(nodes, nodes[1:]):
        result += C.integral(integrand, a, b, rel_tol=R("1e-32"), abs_tol=R("1e-34"))
    require(result.is_finite() and 0 in result.imag)
    tail = (
        2
        * sum(2 * w / s**2 for s, w in sw)
        * ((t - 2) * nodes[-1]).exp()
        / (r * (2 - t))
    )
    return result.real + R(0).union(tail)


def check(d):
    validate(d)
    out = {}
    for m, cap in CAPS.items():
        e = enclose(d[m])
        require(0 < e < R(cap) and e.rad() < R("1e-28"))
        out[m] = e
    return out


if __name__ == "__main__":
    t, e = bracket()
    print("Unique M=1 minimizer s", t.str(20), "gap", e.str(20))
    require(len(sys.argv) <= 2)
    for m, e in check(load(Path(sys.argv[1]) if len(sys.argv) > 1 else FILE)).items():
        print("M =", m, "trial gap", e.str(20))
