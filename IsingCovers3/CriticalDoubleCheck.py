"""Coefficient tests for CriticalDouble.md. No floating point arithmetic."""
from collections import Counter
from itertools import combinations, product
from random import Random
from functools import lru_cache
from MinimalCumulantsCheck import coefficient, feasible, subsets


def bits(U):
    while U:
        b = U & -U
        yield b.bit_length()-1
        U ^= b


def components(E, M, S):
    """Return None for odd incidence. Edges occupy the low bit positions."""
    d = {}
    parity = set()
    for i in bits(S):
        incidence = E[i] if i < len(E) else (M[i-len(E)],)
        u = 1 << i
        for v in incidence:
            parity.symmetric_difference_update({v})
            u |= d.get(v, 0)
        for v in list(d):
            if d[v] & u:
                d[v] = u
        for v in incidence:
            d[v] = u
    if parity:
        return None
    out = {}
    for v, k in d.items():
        out.setdefault(k, set()).add(v)
    return out


def prepare(E, M):
    all_edges = (1 << len(E)) - 1
    full = (1 << (len(E) + len(M))) - 1
    assert feasible(E, M, all_edges)
    C = {}
    W = {}
    feasible_subsets = []
    even = []
    for S in range(full+1):
        L = components(E, M, S)
        if L is None:
            continue
        C[S] = L
        w = 1
        for u, V in L.items():
            s = (u >> len(E)).bit_count()
            beta = (u & all_edges).bit_count() + 1 - len(V)
            w <<= beta + max(0, s-1)
        W[S] = w
        if S and len(L) == 1:
            if S <= all_edges:
                even.append(S)
            if S != full and S | all_edges == full:
                feasible_subsets.append(S & all_edges)
    # The moment-cumulant recursion keeps the lowest occurrence in its first part.
    parts = {S: [a for a in subsets(S) if a & (S & -S) and a in W] for S in W if S}

    def value(active):
        @lru_cache(None)
        def moment(S):
            return 0 if any(u in active for u in C[S]) else W[S]

        @lru_cache(None)
        def cumulant(S):
            return moment(S) - sum(cumulant(a)*moment(S^a) for a in parts[S])

        ans = (-1)**(len(M)//2 - 1)*cumulant(full)
        cumulant.cache_clear()
        moment.cache_clear()
        assert ans % 2 == 0
        return ans//2

    def via_site_parity(neg, lift):
        # Every variable has one or two possible site-incidence vectors.
        # Count zero XOR by binary elimination independently of the component rule.
        forms = []
        for i, (a, b) in enumerate(E):
            s = (neg >> i) & 1
            v = (1 << (2*a)) ^ (1 << (2*b+s))
            alt = (1 << (2*a+1)) ^ (1 << (2*b+1-s))
            forms.append((v, v ^ alt if lift else None))
        for i, a in enumerate(M):
            forms.append((1 << (2*a), 3 << (2*a) if lift and i else None))

        def count(S):
            basis = {}
            rhs = 0
            free = 0
            for j in bits(S):
                start, d = forms[j]
                rhs ^= start
                if d is None:
                    continue
                while d and d.bit_length() in basis:
                    d ^= basis[d.bit_length()]
                if d:
                    basis[d.bit_length()] = d
                else:
                    free += 1
            while rhs:
                if rhs.bit_length() not in basis:
                    return 0
                rhs ^= basis[rhs.bit_length()]
            return 1 << free
        w = {S: count(S) for S in C}
        k = {}
        for S in parts:
            k[S] = w[S] - sum(k[a]*w[S^a] for a in parts[S])
        return (-1)**(len(M)//2 - 1)*k[full]

    def verify(neg, direct=True):
        actions = [u for u in even if (u & neg).bit_count() % 2]
        if not actions or any(u & F == u for u in actions for F in feasible_subsets):
            return None
        roots = {}
        for u in actions:
            L = C[full ^ u]
            assert 1 <= len(L) <= len(M)//2
            assert all(b > all_edges for b in L)
            roots[u] = next(k for k in L if k >> len(E) & 1)
        size = {u: (a & all_edges).bit_count() for u, a in roots.items()}
        for u in actions:
            for v in actions:
                if u & v:
                    continue
                assert len(C[full ^ u]) == 2
                assert size[v] != size[u]
                assert (size[v] < size[u]) == (v & roots[u] == v)
        active = set()
        before = last = value(active)
        steps = []
        for u in sorted(actions, key=lambda x: (size[x], x)):
            active.add(u)
            now = value(active)
            steps.append(now-last)
            last = now
        assert min(steps) >= 0 and sum(steps) > 0, (E, M, neg, steps)
        assert before == via_site_parity(0, False)
        assert last == via_site_parity(neg, True)
        if direct:
            P = [(1, 0) if neg >> j & 1 else (0, 1) for j in range(len(E))]
            assert before == coefficient(E, M, [(0,)]*len(E), 0, 1)
            assert last == coefficient(E, M, P, 0, 2)
        return steps

    return verify, value


def main():
    counts = Counter()
    for n in range(1, 6):
        E = [(i, i+1) for i in range(n) for _ in range(2)]
        M = (0, 0, n, n)
        verify, value = prepare(E, M)
        for P in range(1, 1 << n):
            steps = verify(sum(1 << (2*j) for j in bits(P)), n <= 3)
            assert steps and min(steps) >= 0
            counts["chains"] += 1
            if n == 3 and P == 7:
                seq = [value(S) for S in (set(), {48}, {48, 3})]
                assert seq[-1] < seq[-2]
                print("Three switches, sorted increments", steps,
                      "unsorted first two", [b-a for a, b in zip(seq, seq[1:])])
    for E, M in [
        (list(combinations(range(4), 2)), (0, 1, 2, 3)),
        ([(0, 1)]*3, (0, 1)),
        ([(0, 1)]*3, (0, 0, 0, 1)),
        ([(0, 1), (0, 1), (0, 2), (1, 3), (2, 3), (2, 3)], (0, 1, 2, 3)),
        ([(0, 1), (0, 2), (0, 2), (1, 2), (1, 2)], (0, 1, 2, 2)),
    ]:
        verify, _ = prepare(E, M)
        gaps = Counter()
        for neg in range(1 << len(E)):
            steps = verify(neg)
            if steps is not None:
                gaps[sum(steps)] += 1
                counts["fixed"] += 1
        print("Edges", len(E), "marks", M, "critical gaps", sorted(gaps.items()))
    rng = Random(306124)
    for _ in range(320):
        n = rng.randrange(2, 6)
        E = [(i, rng.randrange(i)) for i in range(1, n)]
        E += [tuple(rng.sample(range(n), 2)) for _ in range(rng.randint(1, 3))]
        deg = Counter(x for e in E for x in e)
        M = [i for i in range(n) if deg[i] % 2]
        while len(M) < 4:
            M.extend([rng.randrange(n)]*2)
        rng.shuffle(M)
        verify, _ = prepare(E, M)
        steps = verify(rng.randrange(1 << len(E)))
        if steps is not None:
            counts["random"] += 1
    print("Critical cases passed", sorted(counts.items()))


if __name__ == "__main__":
    main()
