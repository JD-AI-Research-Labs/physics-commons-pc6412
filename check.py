"""Independent finite diagnostics for PC-6412. Run with python3 check.py."""

from itertools import combinations, permutations
from math import comb, factorial, prod

N = 5
# A triangular bipyramid. The two apices 3, 4 are not joined.
EDGES = tuple(e for e in combinations(range(N), 2) if e != (3, 4))
SIZE = 1 << len(EDGES)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def count_components(mask):
    labels = list(range(N))
    for bit in bits(mask):
        u, v = EDGES[bit.bit_length() - 1]
        a, b = labels[u], labels[v]
        labels = [a if label == b else label for label in labels]
    return len(set(labels))


def submasks(mask):
    sub = mask
    while True:
        yield sub
        if not sub:
            return
        sub = (sub - 1) & mask


def expansion_check():
    components = [count_components(m) for m in range(SIZE)]
    edges = [bin(m).count('1') for m in range(SIZE)]
    bridge = [any(components[m ^ b] > components[m] for b in bits(m))
              for m in range(SIZE)]
    trials = 0
    for q in range(4, 4 + N + len(EDGES) + 1):
        flows = [q ** (edges[m] - N + components[m]) for m in range(SIZE)]
        # Subset Moebius transform computes the inner alternating sum.
        for bit in bits(SIZE - 1):
            for m in range(SIZE):
                if m & bit:
                    flows[m] -= flows[m ^ bit]
        for m in range(SIZE):
            if bridge[m] and flows[m] != 0:
                raise ArithmeticError(("bridge", q, m))
        for values in ((-1,) * len(EDGES), (-2, 1, 2, -1, 2, -2, 1, -1, -2)):
            weight = [prod(values[b.bit_length() - 1] for b in bits(m))
                      for m in range(SIZE)]
            complement = [prod(q + values[b.bit_length() - 1] for b in bits(m))
                          for m in range(SIZE)]
            for graph in range(SIZE):
                fk = sum(q ** components[m] * weight[m] for m in submasks(graph))
                centered = sum(weight[m] * complement[graph ^ m] * flows[m]
                               for m in submasks(graph) if not bridge[m])
                if q ** edges[graph] * fk != q ** N * centered:
                    raise ArithmeticError(("expansion", q, graph, values))
                trials += 1
    print("Graph / weight / evaluation comparisons", trials)
    print("Edge sets with a bridge per evaluation", sum(bridge))


def parallel_check():
    # K_{2,6} in K_{2,8} with a degree-six terminal fixed at a hub.
    # The other hub is forced. The first cycle uses two interior vertices.
    ordered = list(permutations(range(8), 6))
    grouped = {(p[0], p[1], tuple(sorted(p[2:]))) for p in ordered}
    images = {tuple(sorted(p)) for p in ordered}
    if not (len(grouped) * factorial(4) == len(ordered)
            and len(images) == comb(8, 6) <= len(grouped)):
        raise ArithmeticError("parallel grouping")
    print("Ordered placements / grouped placements / images",
          len(ordered), len(grouped), len(images))


if __name__ == "__main__":
    expansion_check()
    parallel_check()
