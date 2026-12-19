"""Exercise the cycle changes in the paper, including cuts beside a marker.

The examples use a star of local edits to the data and a path through the
tags. Computations use exact symbols. Only Python's standard library is needed.
"""
from array import array
from collections import defaultdict
from itertools import islice
from zlib import crc32
from distances import GOLDEN, NO_LOOP, compatible


def tiles(size, a, b):
    if size == 0:
        yield b""
    for block in (a, b):
        if size >= len(block):
            for word in tiles(size - len(block), a, b):
                yield block + word


def unique_windows(word, width):
    # A short checksum is just a bucket index. A repeated bucket triggers
    # a byte-for-byte comparison with every prior member of that bucket.
    view = word + word[:width - 1]
    first = {}
    extra = defaultdict(list)
    for i in range(len(word)):
        part = view[i:i + width]
        k = crc32(part)
        if k in first:
            j = first[k]
            assert view[j:j + width] != part
            assert all(view[j:j + width] != part for j in extra[k])
            extra[k].append(i)
        else:
            first[k] = i
    return len(word)


def build(kind):
    # Vertex v lies outside the cycle. Words for loops include the first v
    # and omit the last v. The length equals the number of traversed edges.
    if kind == "golden":
        graph, v, cycle = GOLDEN, 1, bytes([0])
        a, b = bytes([1, 0]), bytes([1, 0, 0])
    else:
        assert kind == "no loop"
        graph, v, cycle = NO_LOOP, 2, bytes([0, 1])
        a, b = bytes([2, 0, 1]), bytes([2, 0, 1, 0, 1])
    p = len(cycle)
    n, H, t, bound = 2700, 18, 41, 6
    P = 16 * bound
    J = 16 * (t + P + bound)
    frame = bytes([v]) + cycle * (H // p)
    tags = list(islice(tiles(t, a, b), P))
    assert len(set(tags)) == P
    original = (a + b) * ((n - t - len(frame)) // len(a + b))
    copies = [frame + tag + original for tag in tags]
    end_tag = len(frame) + t
    tree = [(j - 1, j, end_tag, t) for j in range(1, P)]
    for start in range(0, len(original), 5 * len(a + b)):
        change = original[:start] + b + a + original[start + len(a + b):]
        altered = [end_tag + k for k, (x, y) in enumerate(zip(original, change)) if x != y]
        stop = max(altered) + 1
        assert min(altered) >= stop - bound
        tag = stop % P
        tree.append((tag, len(copies), stop, bound))
        copies.append(frame + tags[tag] + change)
    ell = len(copies)
    assert all(len(w) == n and compatible(graph, w) for w in copies)
    assert len(set(copies)) == ell and len(tree) == ell - 1
    cross = {}
    for a_id, b_id, j, limit in tree:
        left, right = (a_id, j), (b_id, j)
        cross[left], cross[right] = cross.get(right, b_id), cross.get(left, a_id)
    # At a fixed phase check the final permutation, after all transpositions.
    for (src, stop), dst in cross.items():
        size = t if stop == end_tag else bound
        assert copies[src][:stop-size] == copies[dst][:stop-size]
        assert copies[src][stop:] == copies[dst][stop:]
    who = array("H")
    raw = bytearray()
    used = bytearray(n * ell)
    src = 0
    for k in range(n * ell):
        i = k % n
        assert not used[src * n + i]
        used[src * n + i] = 1
        who.append(src)
        raw.append(copies[src][i])
        src = cross.get((src, i + 1), src)
    assert src == 0 and all(used)
    word = bytes(raw)
    assert compatible(graph, word)
    projected = bytes(int(x == v) for x in word)
    assert projected.count(bytes(H)) == ell
    assert all(word[k:k + len(frame)] == frame for k in range(0, len(word), n))
    return graph, cycle, word, copies, who, (n, H, t, bound, J, end_tag)


def faithful(word, copies, who, params):
    n, H, t, bound, J, end_tag = params
    assert J < n
    amount = len(word)
    doubled = word + word[:n]
    original = [w + w for w in copies]
    marked = bytearray(amount)
    for i in range(amount):
        if who[i - 1] != who[i]:
            r = t if i % n == end_tag else bound
            for j in range(1, r + 1):
                marked[(i - j) % amount] = 1
    errors = 0
    for i in range(amount):
        phase = i % n
        if doubled[i:i+n] != original[who[i]][phase:phase+n]:
            errors += 1
            assert marked[i]
    count = peak = sum(marked[:J])
    for i in range(amount):
        count += marked[(i + J) % amount] - marked[i]
        peak = max(peak, count)
    assert 2 * peak < J
    return errors, peak


def laps(word, cycle, params, which):
    n, H, t, bound, J, end_tag = params
    p = len(cycle)
    out = bytearray()
    starts = array("I")
    for j, k in enumerate(range(0, len(word), n)):
        slot = word[k:k+n]
        if j not in which:
            out.extend(slot)
            starts.extend(range(k, k+n))
            continue
        out.extend(slot[:1] + cycle + slot[1:])
        starts.append(k)
        # The leading zero fragment is aligned with the right endpoint.
        for i in range(1, H + p + 1):
            remaining = H + p + 1 - i
            starts.append(k + i - (p if remaining <= H else 0))
        starts.extend(range(k + H + 1, k + n))
    assert len(out) == len(starts) == len(word) + len(which) * p
    return bytes(out), starts


def normalize(part, p, H, v):
    # Only the visible portion of each run is used, even at the cut.
    out = bytearray()
    i = 0
    while i < len(part):
        if part[i] == v:
            out.append(v)
            i += 1
            continue
        j = part.find(bytes([v]), i)
        if j < 0:
            j = len(part)
        out.extend(part[i+p if j-i>H else i:j])
        i = j
    return bytes(out)


def check(kind):
    graph, cycle, word, copies, who, params = build(kind)
    n, H, t, bound, J, end_tag = params
    p, ell = len(cycle), len(copies)
    L = n + J + 3 * p
    assert 2 * n - H - p > L
    wrong, peak = faithful(word, copies, who, params)
    normal = unique_windows(word, n + J)
    left = set(range(0, ell - 1, 2))
    right = set(range(1, ell, 2))
    if ell % 2 == 0:
        left.remove(ell - 2)
        right.remove(ell - 1)
    right.add(ell - 1)
    out_a, projected_a = laps(word, cycle, params, left)
    out_b, projected_b = laps(word, cycle, params, right)
    assert compatible(graph, out_a) and compatible(graph, out_b)
    assert len(out_b) == len(out_a) + p
    assert unique_windows(out_a, L) == len(out_a)
    assert unique_windows(out_b, L) == len(out_b)
    original = word + word[:L]
    tests = 0
    for lap, ptr in ((out_a, projected_a), (out_b, projected_b)):
        for other in (out_a, out_b):
            stream = lap + other[:L]
            # Exhaust all leading/trailing cuts through a marker in three
            # separated slots, and sample the remainder on a fixed grid.
            probes = set(range(0, len(lap), 509))
            for slot in (0, ell // 2, ell - 1):
                pos = ptr.index(slot * n)
                for off in range(-2, H + p + 4):
                    probes.add((pos + off) % len(lap))
                    probes.add((pos + off - L) % len(lap))
            for i in probes:
                result = normalize(stream[i:i+L], p, H, max(max(g) for g in graph))
                assert len(result) >= n + J
                assert result == original[ptr[i]:ptr[i]+len(result)]
                tests += 1
    positions = array("i", [-1]) * len(word)
    for i, z in enumerate(projected_a):
        positions[z] = i
    for i, z in enumerate(projected_b):
        assert positions[z] >= 0 and abs(positions[z] - i) <= 3 * p
    return (kind, ell, normal, len(out_a), len(out_b), wrong, peak, tests)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for name in ("golden", "no loop"):
        print(*check(name), flush=True)
