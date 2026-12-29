"""Exact rooted counts for ConnectedCurrents.md. Python 3.11+, standard library."""
from collections import Counter
from itertools import product, permutations
from random import Random


def verts(edges):
    return {i for edge in edges for i in edge}


def connected(edges, V, drop=None):
    S = V - {drop}
    if not S:
        return True
    A = {next(iter(S))}
    while True:
        k = len(A)
        for i, j in edges:
            if drop != i and drop != j and (i in A or j in A):
                A.update((i, j))
        if k == len(A):
            return len(A) == len(S)


def odd(edges):
    d = Counter(i for e in edges for i in e)
    return sorted(i for i, k in d.items() if k % 2)


def tours(edges):
    # Start with edge 0 in one orientation. Count undirected transition
    # systems with one circuit by enumerating the remaining steps.
    adj = {v: [] for v in verts(edges)}
    for k, (i, j) in enumerate(edges):
        adj[i].append((1 << k, j))
        adj[j].append((1 << k, i))

    def walk(u, mask):
        if not mask:
            return int(u == edges[0][0])
        return sum(walk(v, mask ^ b) for b, v in adj[u] if b & mask)

    return walk(edges[0][1], (1 << len(edges)) - 2)


def marked_edges(E, M):
    return E + [(a, -1) for a in M]


def all_lifts(E, P, m):
    """Each occurrence has its own permutation. The stubs are forced by parity."""
    M = odd(E)
    for sheets in product(range(m), repeat=len(E)):
        A = [(m * u + b, m * v + p[b]) for (u, v), p, b in zip(E, P, sheets)]
        S = odd(A)
        if [u // m for u in S] == M and connected(A, verts(A)):
            yield A, S


def check(E, P, m):
    V = verts(E)
    M = odd(E)
    assert connected(E, V) and len(M) >= 2
    base = marked_edges(E, M)
    T = tours(base)
    assert T > 0
    d = Counter(i for e in base for i in e)
    cuts = {v for v in V if d[v] == 4 and not connected(base, V | {-1}, v)}
    B = 1 << (len(E) + 1 - len(V))
    mass = [0] * m
    good = [True] * m
    count = [0] * m
    for A, S in all_lifts(E, P, m):
        W = verts(A)
        root = S[0] % m
        b = 1 << (len(A) + 1 - len(W))
        t = tours(marked_edges(A, S))
        split = Counter(x // m for x in W)
        exact = all(k == 1 or (k == 2 and x in cuts) for x, k in split.items())
        assert t * B <= b * T and ((t * B == b * T) == exact)
        good[root] &= exact
        mass[root] += b
        count[root] += t
    for a, c, ok in zip(mass, count, good):
        assert c >= T and a >= B and (a == B) == ok
    return B, mass


def leading_example(m):
    # Expand each edge as 1+t*s_i*s_j, i.e. J=atanh(t)=t+O(t^3).
    # The cancelled cosh factors do not affect spin moments.
    E = [(0, 4), (1, 4), (2, 5), (3, 5), (4, 5), (4, 5)]
    pairs = []
    for k, (u, v) in enumerate(E):
        for i in range(m):
            j = (1-i if k == 5 and m == 3 and i < 2 else i)
            pairs.append((1 << (m*u + i)) | (1 << (m*v + j)))
    from itertools import combinations
    Z = [Counter() for _ in range(7)]
    for k in range(7):
        for L in combinations(pairs, k):
            parity = 0
            for e in L:
                parity ^= e
            Z[k][parity] += 1

    def moment(mark):
        a = []
        for k in range(7):
            a.append(Z[k][mark] - sum(Z[j][0] * a[k-j] for j in range(1, k+1)))
        return a

    def conv(a, b, k):
        return sum(a[j] * b[k-j] for j in range(k+1))

    result = []
    for i in range(m):
        f = [0] * 7
        for p, q, r in product(range(m), repeat=3):
            a, b, c, d = (1 << i, 1 << (m+p), 1 << (2*m+q), 1 << (3*m+r))
            M = a | b | c | d
            terms = [(moment(a | u), moment(M ^ (a | u))) for u in (b, c, d)]
            all_four = moment(M)
            for k in range(7):
                f[k] += sum(conv(x, y, k) for x, y in terms) - all_four[k]
        assert f[:6] == [0] * 6
        result.append(f[6])
    return result


def main():
    base, lifted = leading_example(1), leading_example(3)
    assert base == [8] and lifted == [12, 12, 8]
    print("Mixed cumulant, degree six", base, lifted)
    # A lobe with arbitrary monodromy at a degree-four cut.
    I = (0, 1, 2)
    R = (1, 2, 0)
    X = (1, 0, 2)
    for E, P in [
        ([(0, 1), (1, 2), (1, 3), (3, 1)], [I, I, I, R]),
        ([(0, 1)] * 3, [I, I, X]),
        ([(0, 1), (0, 2), (0, 3), (0, 4), (4, 0)], [I, I, I, I, R]),
        ([(0, 1), (0, 2), (0, 3), (1, 2), (2, 3), (1, 3)], [I, I, I, X, R, I]),
    ]:
        print("Example", check(E, P, 3))

    # Exhaustive edge permutations in the indicated small examples.
    for m, E in [(2, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 1), (2, 3)]),
                 (3, [(0, 1)] * 3), (3, [(0, 1), (1, 2), (1, 3), (3, 1)])]:
        cases = strict = 0
        for P in product(permutations(range(m)), repeat=len(E)):
            b, mass = check(E, P, m)
            cases += 1
            strict += sum(a > b for a in mass)
        print("All permutations", m, len(E), cases, "strict roots", strict)

    rng = Random(212019)
    for m, size, trials in [(2, 8, 90), (3, 6, 90), (4, 5, 40), (5, 4, 24)]:
        strict = 0
        markers = Counter()
        for _ in range(trials):
            while True:
                n = rng.randrange(3, size + 2)
                E = [(a, rng.randrange(a)) for a in range(1, n)]
                E += [tuple(rng.sample(range(n), 2)) for _ in range(size + 1 - n)]
                s = len(odd(E))
                if s >= 2:
                    break
            markers[s] += 1
            P = [tuple(rng.sample(range(m), m)) for _ in E]
            b, mass = check(E, P, m)
            strict += sum(a > b for a in mass)
        print("Sample", m, size, trials, "strict roots", strict, "stubs", sorted(markers.items()))


if __name__ == "__main__":
    main()
