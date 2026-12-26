from copy import deepcopy
from verify import check, validate, load, unique
import json


def reject(fn, d):
    try:
        fn(d)
    except ValueError:
        return
    raise AssertionError("accepted invalid certificate")


d = load()
reject(lambda s: json.loads(s, object_pairs_hook=unique), '{"3":[], "3":[]}')
reject(validate, [])
reject(validate, dict(d, extra=[]))
reject(validate, {"2": d["2"]})
for m, v in d.items():
    for bad in [v[1:], v[::-1], [v[0]] * len(v), [v[0] + [0]] + v[1:]]:
        reject(validate, {**d, m: bad})
    for value in [0, -1, True, 3.0, "3", None, 10**9 + 1]:
        for j in range(2):
            x = deepcopy(d)
            x[m][-1][j] = value
            reject(validate, x)
    for j, value in [(0, 2 * 10**8), (1, 10**8 - 1)]:
        x = deepcopy(d)
        x[m][0][j] = value
        reject(validate, x)
    for j, value in [(0, 1_000_000_000), (1, 1)]:
        x = deepcopy(d)
        x[m][-1][j] = value
        validate(x)
        reject(check, x)
print("Rejected 64 malformed inputs and six valid menus missing their cost targets.")
