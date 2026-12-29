"""Exact checks for OpenChains.md. The chain test first sums the
internal spin of each link. The cactus test keeps one whole fibre at a time.
All polynomials are in exp(-2h) before conversion to w/4.
"""
from itertools import combinations
from random import Random
from HighFieldCheck import add,shift,minus,mult
from FourPortsCheck import poly,cut
from ReconnectionCheck import ratio
from RingSplittingCheck import angular


def chains(m,core,weights,f):
    u,v=weights
    def arm(a,b):
        # Each None terminal is a free spin with zero field.
        def term(d,i,k):
            if i is None:return 1+d
            return d if i==k else 1
        r,s=(term(u,a,k)*term(v,b,k) for k in (0,1))
        return (r,s),(r,-s)
    N=sum(f)+m+1
    def state(j):
        # j=0 means loops with one free copy. j>=1 means one chain
        # through sites 0 through j-1 with loops at all other sites.
        out=[() for _ in range(m+2)]
        for w in range(1<<m):
            a=[(w>>k)&1 for k in range(m)]
            L=[None]+a[:j]+[None]
            links=list(zip(L,L[1:]))+[(b,b) for b in a[j:]]
            p,q=(1,),()
            for x,y in links:
                z,h=arm(x,y)
                p,q=mult(p,z),add(mult(q,z),mult(p,h))
            t=sum(b*c for b,c in zip(a,f))
            c=cut(w,core)
            for k,i in enumerate(a+[0]):
                out[k]=add(out[k],shift(p,t,c*(-1)**i))
            out[-1]=add(out[-1],shift(q,t,c))
        P=poly(out[m],N,False)
        return P,[ratio(poly(h,N,True),P,16) for h in out[:m]+out[-1:]]
    P,L=state(0)
    for j in range(1,m+1):
        Q,H=state(j)
        assert min(ratio(P,Q,16))>=0
        for a,b in zip(L,H):
            assert all(i<=k for i,k in zip(a,b))
        P,L=Q,H
    return m*(m+1)


def orbit(p,a):
    h={a}
    t=p[a]
    while t!=a:
        h.add(t)
        t=p[t]
    return h


def prune(maps,x):
    S={x}
    counts=[len(S)]
    full=[]
    for p in maps:
        for a in S:
            h=orbit(p,a)
            if h<=S:full.append(len(h))
        S=S|{k for k,v in enumerate(p) if v in S}
        counts.append(len(S))
    return counts, max(full,default=0)


def cactus(maps):
    # The base is a chain of triangles. Joint layers a_0,...,a_r
    # and a private layer b_j between a_{j-1} and a_j. All edges
    # are straight except b_j(i) -- a_{j-1}(p_j(i)).
    m=len(maps[0])
    words=[[s>>k&1 for k in range(m)] for s in range(1<<m)]
    vals=[shift((1,),sum(a)) for a in words]
    for p in reversed(maps):
        prev=[]
        for a in words:
            R=()
            for b,P in zip(words,vals):
                c=1
                Q=(1,)
                for i in range(m):
                    if a[i]==b[i]:c*=2
                    t=a[p[i]]
                    Q=mult(Q,tuple((3 if b[i]==v else 1)*(5 if t==v else 1)
                                  for v in (0,1)))
                R=add(R,shift(mult(P,Q),sum(a),c))
            prev.append(R)
        vals=prev
    N=(1+2*len(maps))*m
    Z=poly(add(*vals),N,False)
    return [ratio(poly(add(*(shift(v,c=(-1)**a[i]) for v,a in zip(vals,words))),
                       N,True),Z,20) for i in range(m)]


def cycle(word):
    p=[0]*len(word)
    for a,b in zip(word,word[1:]+word[:1]):p[a]=b
    return p


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    rng=Random(483690)
    n=0
    for m in range(1,8):
        for it in range(3):
            E=[(a,b,rng.randint(2,9)) for a,b in combinations(range(m),2)
               if rng.random()<.55]
            n+=chains(m,E,(2,3+it),[rng.randrange(3) for _ in range(m)])
    print("Local high-field comparisons, including internal sums:",n,"through degree 16")
    E=[(0,1,2),(1,2,3),(2,3,4),(0,3,6)]
    D=[(0,2,2),(2,1,5)]
    A=[(i,i) for i in range(4)]+[(4,5)]
    B=[(4,0),(0,1),(1,2),(2,3),(3,5)]
    X,Y=[angular(t,E,1,D,4) for t in (A,B)]
    assert all(a<=b for a,b in zip(X,Y))
    print("Angular mixed derivatives through degree five:",len(X))
    p=[cycle(w) for w in ((0,1,2,3,4,5),(0,2,4,1,5,3),(0,4,3,5,2,1))]
    assert any(p[0][p[1][i]]!=p[1][p[0][i]] for i in range(6))
    base=cactus([[0]]*3)[0]
    lift=cactus(p)
    print("Six sheets and three triangles, 42 spins in the cover")
    for i,val in enumerate(lift):
        counts,full=prune(p,i)
        assert not full
        gaps=[a-b for a,b in zip(val,base)]
        assert all(t>0 if j>=3 else t==0 for j,t in enumerate(gaps))
        print("Lift",i,"contact counts and final number of retained links",counts)
    print("All six root gaps positive at degrees 3 through 20 and zero below")
    # At depth four a full six-cycle is no longer ruled out by counting.
    fourth=cycle((0,1,2,3,4,5))
    print("Four-cycle chain, full periods detected at each root:",
          [prune(p+[fourth],i)[1] for i in range(6)])
    print("PASS")


if __name__=="__main__":main()
