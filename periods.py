"""Minimum cyclic window lengths by direct enumeration of short legal periods."""
from distances import EXAMPLES, compatible


def languages(graph, limit):
    # Words are grown from all possible first vertices.
    layer = [bytes([q]) for q in range(len(graph))]
    for n in range(1, limit + 1):
        yield layer
        if n < limit:
            layer = [w + bytes([z]) for w in layer for z in graph[w[-1]]]


def distinct(w, k):
    N = len(w)
    x = w + w
    return len({x[i:i+k] for i in range(N)}) == N


def widths(graph, last):
    sizes = []
    counts = [0]
    powers = [[int(i == j) for j in range(len(graph))] for i in range(len(graph))]
    result = []
    for n, words in enumerate(languages(graph, last), 1):
        sizes.append(len(words))
        lowest = next(j for j, t in enumerate(sizes, 1) if t >= n)
        best = None
        primitive = 0
        all_periodic = 0
        for w in words:
            if not compatible(graph, w):
                continue
            all_periodic += 1
            # Retain only the unique least rotation of a primitive word.
            if any(w[i:] + w[:i] <= w for i in range(1, n)):
                continue
            primitive += 1
            if best == lowest:
                continue
            for k in range(lowest, best or n + 1):
                if distinct(w, k):
                    best = k
                    break
        powers = [[sum(powers[q][j] for q in graph[i]) for j in range(len(graph))]
                  for i in range(len(graph))]
        trace = sum(row[i] for i, row in enumerate(powers))
        counts.append(n * primitive)
        assert all_periodic == trace
        assert sum(counts[d] for d in range(1, n+1) if n % d == 0) == trace
        assert (best is None) == (primitive == 0)
        result.append((n, lowest, best, primitive))
    return result


def compare():
    out = {}
    for name, graph in EXAMPLES:
        last = 16 if name == "binary" else (22 if name == "golden" else 32)
        out[name] = widths(graph, last)
        if name == "binary":
            for n, lower, best, amount in out[name]:
                assert lower == best == max(1, (n - 1).bit_length())
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for name, rows in compare().items():
        print(name)
        for row in rows:
            print(*row)
