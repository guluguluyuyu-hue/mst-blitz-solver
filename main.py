"""Fast exact minimum spanning tree solver (Python 3.13, stdlib only).

Reads the only file in /input (<id>.in): the first line holds n (vertices)
and m (edges); each of the next m lines holds u, v and w, an undirected
edge between vertices u and v (numbered 0 to n - 1) of weight w, where
0 <= w < 2**62. Writes /output/<id>.out with one line: the total weight
of a minimum spanning tree of the whole graph, or -1 when the graph is
not connected. A graph of one vertex is connected and its answer is 0.

Method: Kruskal's algorithm -- sort the edges by exact integer weight,
then union-find (path halving + union by size). Loops are dropped while
parsing (no spanning tree uses them); repeated edges and equal weights
are handled naturally by the sort and the union-find. The scan stops as
soon as n - 1 tree edges are taken, so on dense graphs most sorted edges
are never examined. All weights stay exact Python ints: nothing is read
or ordered as a float, and the total is written in full (it can pass
2**63).

Speed notes: the whole input is read as bytes and split once with the
C-level `bytes.split` + `map(int, ...)`, edges are stored as plain
(w, u, v) tuples so `list.sort` compares weights first in C, and the
find operations are inlined in the main loop (no per-edge function
calls). No input is read from stdin and nothing is printed to stdout:
the grader closes stdin and ignores stdout.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    """Return the MST total weight of the graph in `data` (bytes), or -1."""
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    need = n - 1
    # Loops can never join vertices, so fewer than n - 1 non-loop edges
    # means the graph is disconnected before any sorting is needed.
    # The zip over strided slices builds the (w, u, v) tuples in C.
    edges = [(w, u, v) for w, u, v in
             zip(nums[4::3], nums[2::3], nums[3::3]) if u != v]
    if len(edges) < need:
        return -1

    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        # Find with path halving, inlined for speed.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    name = next((x for x in names if x.endswith(".in")), names[0])
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(OUTPUT_DIR, stem + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
