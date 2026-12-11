"""Local tests for main.py: public examples, random graphs vs a Prim
reference, and a large-graph benchmark. Run: python3 test_solver.py
"""
import heapq
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main

KIT = os.path.expanduser(
    "~/workspace/make-fun/mst-blitz/kit/u-hamsyh-minimum-spanning-tree-"
    "blitz-fastest-solver-0ebf78fa-kit"
)


def prim_reference(n, edges):
    """Independent O(m log n) Prim check; returns MST weight or -1."""
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if u == v:
            continue
        adj[u].append((w, v))
        adj[v].append((w, u))
    if n == 1:
        return 0
    seen = [False] * n
    seen[0] = True
    heap = [(w, v) for w, v in adj[0]]
    heapq.heapify(heap)
    total = 0
    count = 1
    while heap and count < n:
        w, v = heapq.heappop(heap)
        if seen[v]:
            continue
        seen[v] = True
        total += w
        count += 1
        for w2, to in adj[v]:
            if not seen[to]:
                heapq.heappush(heap, (w2, to))
    return total if count == n else -1


def test_examples():
    inp = os.path.join(KIT, "examples", "input")
    ref = os.path.join(KIT, "examples", "reference")
    ok = True
    for fname in sorted(os.listdir(inp)):
        with open(os.path.join(inp, fname), "rb") as f:
            data = f.read()
        got = main.solve(data)
        with open(os.path.join(ref, fname[:-3] + ".out")) as f:
            want = int(f.read().strip())
        status = "OK " if got == want else "FAIL"
        if got != want:
            ok = False
        print(f"{status} {fname}: got {got}, want {want}")
    return ok


def test_random(trials=300, seed=20261211):
    rng = random.Random(seed)
    for t in range(trials):
        n = rng.randint(1, 14)
        m = rng.randint(0, 40)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            # Mix tiny weights, zero, huge (incl. > 2**53), duplicates.
            w = rng.choice([
                0, 1, 2, 3,
                rng.randrange(0, 1000),
                rng.randrange(0, 2**62),
                rng.randrange(2**53, 2**54),
                2**62 - 1,
            ])
            edges.append((u, v, w))
        data = f"{n} {m}\n".encode() + b"".join(
            f"{u} {v} {w}\n".encode() for u, v, w in edges)
        got = main.solve(data)
        want = prim_reference(n, edges)
        if got != want:
            print(f"FAIL trial {t}: n={n} m={m} got {got} want {want}")
            print(data.decode())
            return False
    print(f"OK  {trials} random small graphs match the Prim reference")
    return True


def bench():
    rng = random.Random(7)
    # Near the limits: 50,000 vertices, 100,000 edges, weights to 2**62.
    n, m = 50000, 100000
    lines = [f"{n} {m}\n"]
    for i in range(1, n):
        lines.append(f"{i} {rng.randrange(i)} {rng.randrange(2**62)}\n")
    for _ in range(m - (n - 1)):
        lines.append(
            f"{rng.randrange(n)} {rng.randrange(n)} "
            f"{rng.randrange(2**62)}\n")
    data = "".join(lines).encode()
    print(f"bench input: {len(data) / 1e6:.1f} MB, {n} vertices, {m} edges")
    t0 = time.perf_counter()
    ans = main.solve(data)
    t1 = time.perf_counter()
    print(f"bench solve: {t1 - t0:.3f}s, answer {ans}")
    # Dense-ish case: 390 vertices, all pairs (~76k edges).
    n2 = 390
    pairs = [(i, j) for i in range(n2) for j in range(i + 1, n2)]
    lines = [f"{n2} {len(pairs)}\n"]
    for i, j in pairs:
        lines.append(f"{i} {j} {rng.randrange(2**62)}\n")
    data2 = "".join(lines).encode()
    t0 = time.perf_counter()
    ans2 = main.solve(data2)
    t1 = time.perf_counter()
    print(f"bench dense 390v/{len(pairs)}e: {t1 - t0:.3f}s, answer {ans2}")


if __name__ == "__main__":
    ok = test_examples() and test_random()
    bench()
    sys.exit(0 if ok else 1)
