"""Independent Walsh-moment computations for MinimalCumulants.md."""
from collections import Counter
from functools import lru_cache
from itertools import product, permutations
from random import Random


def subsets(s):
    a = s
    while a:
        a = (a - 1) & s
        yield a


def joint(options, nmarks):
    """Exact cumulant at independent uniform spins. A bit denotes a site.
    Each observable is a sum of the indicated Walsh characters.
    """
    opts = list(map(tuple, options))
    full = (1 << len(opts)) - 1

    @lru_cache(None)
    def moment(F):
        parity = Counter({0: 1})
        while F:
            k = (F & -F).bit_length() - 1
            F &= F - 1
            more = Counter()
            for u in opts[k]:
                for a, r in parity.items():
                    more[a ^ u] += r
            parity = more
        return parity[0]

    @lru_cache(None)
    def cumulant(F):
        first = F & -F
        ans = moment(F)
        for part in subsets(F ^ first):
            rem = F ^ (part | first)
            m = moment(rem)
            if m:
                ans -= m * cumulant(part | first)
        return ans

    value = (-1)**(nmarks//2-1) * cumulant(full)
    moment.cache_clear()
    cumulant.cache_clear()
    return value


def coefficient(E, marks, P, root, m):
    options = [[1 << (marks[0]*m + root)]]
    for a in marks[1:]:
        options.append([1 << (a*m + i) for i in range(m)])
    for (a, b), p in zip(E, P):
        options.append([(1 << (a*m + i)) ^ (1 << (b*m + j)) for i, j in enumerate(p)])
    return joint(options, len(marks))


def section(E, marks, P, root):
    if not E:
        return True
    m = len(P[0])
    V = sorted(set(marks) | {v for e in E for v in e})
    for S in product(range(m), repeat=len(V)-1):
        sites = dict(zip([v for v in V if v != marks[0]], S))
        sites[marks[0]] = root
        if all(p[sites[u]] == sites[v] for (u, v), p in zip(E, P)):
            return True
    return False


def feasible(E, marks, mask):
    parity = 0
    S = {marks[0]}
    V = set(marks)
    for a in marks:
        parity ^= 1 << a
    L = [e for j, e in enumerate(E) if mask >> j & 1]
    for a, b in L:
        parity ^= (1 << a) ^ (1 << b)
        V.update((a, b))
    if parity:
        return False
    for _ in range(len(V)):
        for a, b in L:
            if a in S or b in S:
                S.update((a, b))
    return V == S


def verify(E, M, perms, m):
    full = (1 << len(E)) - 1
    assert feasible(E, M, full)
    assert not any(feasible(E, M, F) for F in subsets(full))
    c = coefficient(E, M, [(0,)]*len(E), 0, 1)
    assert c > 0
    values = Counter()
    for P in perms:
        for root in range(m):
            h = coefficient(E, M, P, root, m)
            assert h >= c and ((h == c) == section(E, M, P, root))
            values[h] += 1
    print("order", len(M), "edges", len(E), "base", c, "rooted counts", sorted(values.items()))


def main():
    I = (0, 1)
    X = (1, 0)
    C = [(0, 1), (1, 2), (2, 0)]
    tests = [
        ([(0, 1), (1, 2)], [0, 2]),
        ([], [0]*8),
        ([(0, 1)] * 2, [0, 0, 1, 1]),
        (C, [0, 0, 1, 1, 2, 2]),
        (C, [0, 0, 0, 0, 1, 1, 2, 2]),
        (C + [(1, 3), (2, 4)], [0, 0, 1, 2, 3, 4]),
        ([(0, 1), (1, 2), (2, 3), (3, 0)], [0, 0, 1, 1, 2, 2, 3, 3]),
        ([(0, 1), (0, 1), (1, 2), (1, 2)], [0, 0, 1, 1, 2, 2]),
        ([(0, 1), (1, 2), (1, 3), (1, 4), (1, 5)], [0, 1, 2, 3, 4, 5]),
        (C, [0]*4 + [1]*4 + [2]*2),
    ]
    for E, M in tests:
        verify(E, M, product((I, X), repeat=len(E)), 2)
    # A critical support where the ordinary leading terms agree.
    # On deleting the last occurrence all sheets separate.
    E = [(0, 1)] * 3
    for M in [[0, 1], [0, 0, 0, 1], [0]*5 + [1]]:
        a = coefficient(E, M, [(0,)]*3, 0, 1)
        b = coefficient(E, M, [I, I, X], 0, 2)
        d = coefficient(E[:2], M + [0, 1], [(0,)]*2, 0, 1)
        assert d == b - a and d > 0
        print("One exceptional edge, order", len(M), "base", a, "lift", b, "gap", d)
    rng = Random(102319)
    P3 = list(permutations(range(3)))
    verify(C, [0, 0, 1, 1, 2, 2],
           [tuple(rng.choice(P3) for _ in C) for i in range(15)], 3)


if __name__ == "__main__":
    main()
