"""Exact first-zero and equality checks for SpinInsertion.md.

An angular coordinate is encoded by a positive multiple of (cos y, sin y).
At the final site the ordinary zero can be solved for by linearity.
No floating-point comparisons or approximate roots are used.
"""
from random import Random
from itertools import combinations
from TwistDescentCheck import spin_sums


def clique(*v):
    return list(combinations(v,2))


def cycle(*v):
    return list(zip(v,v[1:]+v[:1]))


def graphs():
    for n in (4,6,8,9,10):
        yield [clique(*range(n))]
        yield [cycle(*range(n))+[(0,i) for i in range(2,n-1)]]
    yield [[(i,j) for i in (0,1) for j in range(2,10)]]
    yield [[(i,j) for i in (0,1,2,3) for j in range(4,10)]]
    yield [clique(0,1,2,3),clique(3,4,5,6),clique(1,7,8,9)]
    yield [cycle(0,1,2,3),[(2,4)],cycle(4,5,6),[(4,7)],[(7,8)],[(7,9)]]
    yield [clique(0,1,2,3,4,5),[(5,6)],[(6,7)],[(7,8)],[(8,9)]]
    yield [[(i,i+1)] for i in range(9)]
    yield [[(0,i)] for i in range(1,10)]


def projections(n,edges,blocks):
    # Multi-source search. The input gives the blocks explicitly.
    answer=[]
    for block in blocks:
        p={i:i for e in block for i in e}
        while len(p)<n:
            before=len(p)
            for i,j in edges:
                if i in p and j not in p:p[j]=p[i]
                if j in p and i not in p:p[i]=p[j]
            assert len(p)>before
        answer.append([p[i] for i in range(n)])
    return answer


def parity(p,mask):
    v=0
    for i,b in enumerate(p):
        if mask>>i&1:v^=1<<b
    return v


def check(blocks,rng):
    edges=sum(blocks,[])
    n=1+max(max(e) for e in edges)
    maps=projections(n,edges,blocks)
    sets=[i for i in range(1<<n) if i.bit_count()%2==0]
    counts=[0,0,0,0]
    for size in sorted({1,2,3,n//2,n-1,n}):
        for _ in range(3):
            E=[(i,j,rng.randrange(6,30),rng.randrange(1,6)) for i,j in edges]
            angles=rng.sample(range(n),size)
            effective=[p for p in maps if len({p[i] for i in angles})>=2]
            expected={s for s in sets if all(parity(p,s)==0 for p in effective)}
            t=[(1,0)]*n
            v=spin_sums(E,t)
            assert min(v[i] for i in sets)>0
            remaining=set(sets)
            for i in angles[:-1]:
                t[i]=(4*n,rng.randrange(1,6))
                v=spin_sums(E,t)
                assert v[0]>0
                remaining={s for s in remaining if v[s]>0}
            # Total angle before this step is less than 5/4.
            k=angles[-1]
            t[k]=(0,1)
            b=spin_sums(E,t)[0]
            assert b<0 or (size==1 and b==0)
            t[k]=(-b,v[0])
            v=spin_sums(E,t)
            assert v[0]==0
            assert all(v[s]<=0 for s in remaining)
            assert {s for s in remaining if v[s]==0}==expected
            counts[0]+=1
            counts[1]+=len(sets)
            counts[2]+=len(expected)
            counts[3]+=len(sets)-len(remaining)
    return counts


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(228491)
    data=[check(blocks,rng) for blocks in graphs()]
    a,b,c,d=map(sum,zip(*data))
    print("Graphs:",len(data))
    print("Weighted boundary points:",a)
    print("Even insertion tests:",b)
    print("Equality:",c)
    print("Strict:",b-c)
    print("Strict before last coordinate:",d)
    print("PASS")


if __name__=="__main__":main()
