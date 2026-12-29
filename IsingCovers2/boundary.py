"""Check the local double-cover identity for fixed (possibly asymmetric)
terminal spins. Use rational edge factors exp(2J) and fields exp(2h).
Support weights are computed from the odd/positive-even sector directly.
"""
from fractions import Fraction as Q
from itertools import product,combinations
from functools import lru_cache
from math import prod

def check(n,elist,r):
    es=[(u,v,Q(3+j,2),cross) for j,(u,v,cross) in enumerate(elist)]
    d={}
    for choices in product((0,1,2),repeat=len(es)):
        if not sum(c*e[3] for c,e in zip(choices,es))%2: continue
        odds=0
        vertices=set()
        pieces=[{k} for k in range(n)]
        w=Q(1)
        for (u,v,a,_),c in zip(es,choices):
            if c==0: continue
            w*= (a-1/a)/2 if c==1 else (a+1/a-2)/2
            if c==1: odds^=(1<<u)|(1<<v)
            vertices.update((u,v))
            joined=pieces[u]|pieces[v]
            for i in joined: pieces[i]=joined
        if odds or len(pieces[next(iter(vertices))])!=len(vertices): continue
        S=frozenset(vertices)
        d[S]=d.get(S,0)+2**(1+len(S))*w
    f={frozenset():Q(1)}
    for U in d:
        for W,b in list(f.items()):
            if U.isdisjoint(W): f[U|W]=f.get(U|W,0)+d[U]*b
    count=0
    for pq in product((-1,1),repeat=2):
        for mode in range(2):
            def branch(S,trivial):
                V=[j for j in range(n) if j!=r and j not in S]
                z=0
                for row in product(list(product([-1,1],repeat=2)),repeat=len(V)):
                    x={**dict(zip(V,row)),r:pq}
                    wt=Q(1)
                    for i in V:
                        a=Q(2+mode+2*i,3+mode+i)
                        wt*=a**(sum(x[i])//2)
                    for i,j,a,c in es:
                        if i in S or j in S: continue
                        if trivial: c=0
                        wt*=a**((x[i][0]*x[j][c]+x[i][1]*x[j][1-c])//2)
                    z+=wt
                return z
            lhs=branch(set(),True)
            rhs=sum(w*branch(S,False)*(Q(pq[0]!=pq[1],2) if r in S else 1) for S,w in f.items())
            assert lhs==rhs,(r,pq,mode,lhs,rhs)
            count+=1
    return count

if __name__=="__main__":
    test=[(2,[(0,1,0),(0,1,1)]),
          (4,[(i,j,1) for i,j in combinations(range(4),2)]),
          (5,[(0,1,1),(0,1,0),(1,2,1),(2,3,1),(3,4,1),(3,4,0),(1,3,0)]),
          (6,[(0,1,1),(1,2,0),(2,0,0),(2,3,1),(3,4,0),(4,5,0),(5,3,1)])]
    ncase=0
    for n,e in test:
        for r in range(n):
            ncase+=check(n,e,r)
        print("vertices",n,"passed so far",ncase,flush=True)
    print("Exact boundary checks passed",ncase)

