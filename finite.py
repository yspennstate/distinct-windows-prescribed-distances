"""Direct six-letter enumeration for the ten-state obstruction.

Also check phase rounding on a rational grid, and verify sparse rulers.
"""
from itertools import product
from fractions import Fraction as F


def allowed(w, length, gaps):
    return all(w[i:i+length] != w[i+d:i+d+length] for d in gaps
               for i in range(len(w) - d - length + 1))


def tiny():
    D = (1, 3, 4)
    words = ["".join(q) for q in product("01", repeat=5)]
    graph = {u: [u[1:] + b for b in "01" if allowed(u + b, 2, D)]
             for u in words if allowed(u, 2, D)}
    assert len(graph) == 10
    assert sum(map(len, graph.values())) == 6
    nodes = set(graph)
    removed = []
    while nodes:
        batch = {q for q in nodes if not set(graph[q]) & nodes}
        assert batch
        removed.append(len(batch))
        nodes -= batch
    assert removed == [6, 2, 2]
    assert allowed("00011"*4, 3, D)
    assert allowed("0011"*4, 2, (1, 2, 3))
    return graph


def rulers():
    for k in range(2, 151):
        m = k // 2
        offsets = set(range(m + 1)) | set(range(m, m*m + 1, m))
        assert len(offsets) == 2*m
        assert {j-i for i in offsets for j in offsets if j > i} == set(range(1, m*m+1))


def clocks():
    checks = 0
    for p in (1, 2, 3, 7):
        for D in ((1,), (1, 3, 4), (4, 15, 21, 18400), (10**24, 10**40 - 1, 10**65)):
            A = 101 * p * len(D)
            for j in range(1, 2049):
                beta = F(A * (2048 + j), 2048)
                if all(abs(d - h * beta) > 4*p for d in D
                       for h in {max(1, d // beta), 1 + d // beta}):
                    break
            else:
                raise AssertionError("Grid missed the good intervals")
            Q = p * (beta // p)
            times = {k: p * (k * beta // p) for k in range(-150, 151)}
            for k in range(-150, 150):
                assert times[k+1] - times[k] in (Q, Q+p)
                assert 0 <= k*beta - times[k] < p
                for s in (1, 3, 29, 121, 234):
                    if k+s > 150:
                        continue
                    error = times[k+s] - times[k] - s*beta
                    assert -p < error < p
                    checks += 1
    return checks


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print(tiny())
    rulers()
    print("Rulers", 149)
    print("Rounded intervals", clocks())
