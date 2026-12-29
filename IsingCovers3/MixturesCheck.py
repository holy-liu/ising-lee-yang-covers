"""Exact mixture, cumulants and spectral count checks. Standard library.
Use a pair of matrices of partition functions on vertex subsets to recover
the total weight of every deleted set. No signed-current enumeration needed.
"""
from fractions import Fraction as F
from math import prod
from itertools import combinations,combinations_with_replacement
from functools import lru_cache
from TwistDescentCheck import walsh
from ReconnectionCheck import ratio
from FourPortsCheck import poly
from HighFieldCheck import mult


def subsets(S):
    A=S
    while A:
        yield A
        A=(A-1)&S


def distribution(n,E,S,twist):
    sites=[v for v in range(n) if (S>>v)&1]
    k=len(sites)
    ids={u:i for i,u in enumerate(sites)}
    edges=[]
    D=1
    for u,v,d,e in E:
        if u not in ids or v not in ids:continue
        D*=d
        for i in [0,1]:
            edges.append((2*ids[u]+i,2*ids[v]+(i^(e*twist)),d))
    wt=[prod(d for i,j,d in edges if not ((s>>i)^(s>>j))&1)
        for s in range(4**k)]
    z=sum(wt)
    vals=[0]*(2*k+1)
    for a,t in enumerate(wt):vals[a.bit_count()]+=t
    P=tuple(F(x,wt[0]) for x in poly(tuple(vals),2*k,False))
    H=walsh(wt)

    @lru_cache(None)
    def raw(m,L):
        if not L:return H[m]
        i=L[0]
        if i not in ids:return 0
        return sum(raw(m^(1<<(2*ids[i]+j)),L[1:]) for j in [0,1])
    def norm(L):return F(raw(0,tuple(sorted(L))),z)
    return F(z,D),norm,P


def quad(c,L):
    a,b,r,s=L
    return c((a,b))*c((r,s))+c((a,r))*c((b,s))+c((a,s))*c((b,r))-c(L)


def run(n,E):
    M=1<<n
    U=M-1
    hs,D={},{}
    for S in range(M):
        x,c,P=distribution(n,E,S,0)
        y,e,Q=distribution(n,E,S,1)
        hs[S]=y
        D[S]=x-sum(D[S^A]*hs[A] for A in subsets(S))
        assert D[S]>=0
    # At the last iteration c,e represent two base copies and the cover.
    assert D[0]==1 and D[U]>0
    laws={}
    for R,d in D.items():
        if not d:continue
        y,t,V=distribution(n,E,U^R,1)
        laws[R]=(d*y/x,t)
    assert sum(p for p,_ in laws.values())==1
    count=0
    for k in [2,4]:
        for L in combinations_with_replacement(range(n),k):
            assert c(L)==sum(p*t(L) for p,t in laws.values())
            if k==4:
                a,b,r,s=L
                def dot(t,i,j):return t((i,j))-c((i,j))
                def residual(t):
                    return dot(t,a,b)*dot(t,r,s)+dot(t,a,r)*dot(t,b,s)+dot(t,a,s)*dot(t,b,r)
                K=quad(e,L)
                assert K-quad(c,L)==sum(p*(K-quad(t,L)+residual(t)) for p,t in laws.values())
                assert all(K>=quad(t,L) for _,t in laws.values())
                count+=1
    # For each directional check evaluate the actual variance and mean
    # fourth-cumulant terms separately.
    def moments(t,h):
        def power(k):
            from itertools import product
            return sum(t(L)*prod(h[i] for i in L) for L in product(range(n),repeat=k))
        v=power(2)
        return v,3*v*v-power(4)
    for h in [[1]*n,[1]+[0]*(n-1),[i%4 for i in range(n)]]:
        a,b=moments(c,h)
        v,K=moments(e,h)
        terms=[(p,*moments(t,h)) for p,t in laws.values()]
        first=sum(p*(K-V) for p,_,V in terms)
        second=3*sum(p*(u-a)**2 for p,u,_ in terms)
        assert first>0 and second>0 and K-b==first+second
    # Partition variable is w/4 here. Counts have a geometric probability
    # generating function after normalizing at any interior s.
    A=ratio(P,Q,24)
    assert A[0]==1 and min(A)>=0
    assert mult(ratio((1,),P,24),A)[:25]==tuple(ratio((1,),Q,24))
    return len(laws),count


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    ring=[(0,1,2,0),(1,2,3,0),(2,0,4,1)]
    other=[(a+3,b+3,d,e) for a,b,d,e in ring]
    cases=[(3,ring),(5,ring+[(2,3,2,0),(3,4,3,1),(4,2,5,0)]),
           (6,ring+other+[(0,3,7,0),(1,4,2,1)]),
           (6,[(i,j,2+(i*7+j)%4,(i*j+1)%2) for i,j in combinations(range(6),2)]),
           (7,[(i,j,2+(i+j)%5,(i*j)%2) for i in range(3) for j in range(3,7)])]
    for n,E in cases:
        laws,k=run(n,E)
        print(n,"vertices,",len(E),"edges,",laws,"deletion sets,",k,"fourth-order entries")
    print("All 15 directional decompositions have two strictly positive terms")
    print("All spectral convolutions agree through degree 24")
    print("PASS")


if __name__=="__main__":main()
