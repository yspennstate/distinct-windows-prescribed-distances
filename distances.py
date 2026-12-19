"""Exact finite checks for the distance theorem. Python 3.10+, standard library."""
from collections import Counter, deque
from itertools import combinations, product
from math import comb

BINARY = ((0, 1), (0, 1))
GOLDEN = ((0, 1), (0,))
PAIRS = ((0, 1), (2, 3), (0, 1), (2, 3))
NO_LOOP = ((1,), (0, 2), (0,))
EXAMPLES = (("binary", BINARY), ("golden", GOLDEN), ("no loop", NO_LOOP))


def compatible(graph, word):
    return all(y in graph[x] for x, y in zip(word, word[1:] + word[:1]))


def good(word, width, distances):
    n = len(word)
    return all(
        any(word[(i + t) % n] != word[(i + t + d) % n] for t in range(width))
        for i in range(n) for d in distances
    )


def labels(graph, size, width, distances):
    parts = [bytes([v]) for v in range(len(graph))]
    for k in range(2, size + 1):
        checks = [d for d in distances if d + width <= k]
        parts = [
            u for w in parts for z in graph[w[-1]] for u in (w + bytes([z]),)
            if all(u[-width:] != u[-width-d:-d] for d in checks)
        ]
    return parts


def witness(graph, width, distances):
    """Prune vertices with zero outdegree, then walk to a first recurrence."""
    size = max(distances) + width - 1
    words = labels(graph, size, width, distances)
    lookup = {w: i for i, w in enumerate(words)}
    edges = [[] for _ in words]
    backs = [[] for _ in words]
    for i, w in enumerate(words):
        for z in graph[w[-1]]:
            y = w + bytes([z])
            j = lookup.get(y[1:])
            if j is not None and y[-width:] != y[:width]:
                edges[i].append(j)
                backs[j].append(i)
    degree = list(map(len, edges))
    dead = deque(i for i, k in enumerate(degree) if k == 0)
    while dead:
        for j in backs[dead.popleft()]:
            degree[j] -= 1
            if not degree[j]:
                dead.append(j)
    i = next((i for i, v in enumerate(degree) if v), None)
    if i is None:
        return None
    positions = {}
    trace = bytearray()
    while i not in positions:
        positions[i] = len(trace)
        trace.append(words[i][0])
        i = next(j for j in edges[i] if degree[j])
    word = bytes(trace[positions[i]:])
    assert compatible(graph, word) and good(word, width, distances)
    return word


def least(graph, distances):
    for width in range(1, 17):
        cycle = witness(graph, width, distances)
        if cycle is not None:
            return width, cycle
    raise AssertionError("Increase the finite check limit")


def enumerate_small():
    # If there is any legal cycle there is one of length at most the
    # number of vertices before pruning. Use alphabet**size as an upper bound.
    checks = 0
    for graph in (BINARY, GOLDEN):
        for width in (1, 2, 3):
            for distances in ((1,), (2,), (1, 2), (3,), (1, 3), (2, 3), (1, 2, 3)):
                size = max(distances) + width - 1
                if size > 4:
                    continue
                expected = any(
                    compatible(graph, w) and good(w, width, distances)
                    for n in range(1, 2 ** size + 1)
                    for w in product((0, 1), repeat=n)
                )
                assert (witness(graph, width, distances) is not None) == expected
                checks += 1
    return checks


def tables():
    results = []
    for label, graph in EXAMPLES:
        for m in range(1, 9):
            sizes = Counter()
            cases = {}
            for distances in combinations(range(1, 9), m):
                width, _ = least(graph, distances)
                sizes[width] += 1
                cases.setdefault(width, distances)
            assert sum(sizes.values()) == comb(8, m)
            consecutive = tuple(range(1, m + 1))
            first, word = least(graph, consecutive)
            top = max(sizes)
            results.append((label, m, first, top, cases[top], dict(sorted(sizes.items()))))
    return results


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print("Short independent cyclic enumerations", enumerate_small())
    for row in tables():
        print(*row)
