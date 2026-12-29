"""Exact checks for Junctions.md. Suppress positive spin-independent factors.
A site with real weight H uses exp(2h) = H and tan(y) = t / scale.
An edge with parameter d uses exp(2J) = d.
"""
from itertools import product
from math import prod
from random import Random
from PinnedPhaseCheck import cmul


def plus(u,v):
    return u[0]+v[0],u[1]+v[1]


def times(u,x):
    return u[0]*x,u[1]*x


def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]


def weights(n,edges,h,t,scale):
    for p in product((1,-1),repeat=n):
        w=(prod(d for i,j,d in edges if p[i]==p[j]),0)
        for a,b,s in zip(h,t,p):
            w=cmul(w,(scale*a,b*a) if s==1 else (scale,-b))
        yield p,w


def check(n,rng):
    edges=[(j,j+1,rng.randrange(2,11)) for j in range(n-1)]
    for j in range(n//2):
        i,k=rng.sample(range(n),2)
        edges.append((i,k,rng.randrange(2,11)))
    h=[1]*n
    h[rng.randrange(n)]=rng.randrange(2,8)
    t=[rng.randrange(1,5) for j in range(n)]
    data=list(weights(n,edges,h,t,64))
    a,b=rng.sample(range(n),2)
    sums=[(0,0)]*4
    for p,w in data:
        for i,q in enumerate((1,p[a],p[b],p[a]*p[b])):
            sums[i]=plus(sums[i],times(w,q))
    assert min(sums[0])>0
    assert all(cross(sums[0],v)>0 for v in sums[1:])
    # Four corners and a pair of rational interior factors.
    for c,d in [(-5,-5),(-5,5),(5,-5),(5,5),(-2,3),(4,1)]:
        lhs=(0,0)
        for p,w in data:
            for q,z in data:
                L=(5 if p[a]==q[a] else c)*(5 if p[b]==q[b] else d)
                lhs=plus(lhs,times(cmul(w,z),L))
        rhs=(0,0)
        for i,s in enumerate(sums):
            L=(5-c if i&1 else 5+c)*(5-d if i&2 else 5+d)
            rhs=plus(rhs,times(cmul(s,s),L))
        assert times(lhs,4)==rhs and lhs!=(0,0)


def example():
    # The two triangles meet the middle edge at 0 and 1.
    edges=[(0,1,0),(0,2,0),(2,3,0),(3,0,1),(1,4,0),(4,5,0),(5,1,1)]
    e=[(2*i+r,2*j+(r^s),16) for i,j,s in edges for r in (0,1)]
    total=(0,0)
    for p,w in weights(12,e,[1]*12,[1]*12,6):
        total=plus(total,w)
    assert total[1]==0 and total[0]<0
    return total[0]


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng=Random(50077)
    for n in range(2,7):
        for k in range(12):
            check(n,rng)
    print("Central graphs:",5*12)
    print("Strict rotated moment tests:",5*12*3)
    print("Duplicated-spin interpolation identities:",5*12*6)
    print("Scaled double-cover partition in the example:",example())
    print("PASS")


if __name__=="__main__":main()
