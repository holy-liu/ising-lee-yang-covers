"""Exact checks for BundleTrees.md, including every marked lift.
Each edge is (i,j,exp(2J),permutation). All weights are integers.
"""
from fractions import Fraction
from math import prod
from itertools import combinations_with_replacement
from functools import lru_cache
from random import Random
from ReconnectionCheck import stats,ratio
from TwistDescentCheck import walsh


def obstruction(n,edges,b,sheet):
    for size in range(2,n+1):
        for mask in range(1<<n):
            if not mask>>b&1 or mask.bit_count()!=size:continue
            at={b:sheet}
            stack=[b]
            while stack:
                v=stack.pop()
                for i,j,d,p in edges:
                    if i==v:u,t=j,p[at[v]]
                    elif j==v:u,t=i,p.index(at[v])
                    else:continue
                    if not mask>>u&1:continue
                    if u in at:
                        if at[u]!=t:return size
                    else:
                        at[u]=t
                        stack.append(u)
    return n+99


def cumulants(n,m,E):
    # First use spin characters to obtain all unnormalized moments.
    h=walsh([prod(d for i,j,d in E if ((s>>i)^(s>>j))&1==0)
             for s in range(1<<(n*m))])
    @lru_cache(None)
    def total(mask,L):
        if not L:return h[mask]
        return sum(total(mask^(1<<(L[0]*m+j)),L[1:]) for j in range(m))
    @lru_cache(None)
    def c(x,L):
        k=len(L)
        ans=Fraction((-1)**((k-1)//2)*total(1<<x,L),h[0])
        for a in range(1,1<<k):
            if a.bit_count()%2:continue
            P=tuple(i for j,i in enumerate(L) if a>>j&1)
            Q=tuple(i for j,i in enumerate(L) if not a>>j&1)
            ans-=Fraction((-1)**(len(P)//2)*total(0,P),h[0])*c(x,Q)
        return ans
    return c,total


def check(n,m,E):
    base=[(i,j,d) for i,j,d,p in E]
    lift=[(m*i+k,m*j+p[k],d) for i,j,d,p in E for k in range(m)]
    count=0
    for field in ([1]*n,[i%2 for i in range(n)]):
        P,A=stats(n,base,field)
        Q,B=stats(n*m,lift,[f for f in field for k in range(m)])
        basic=[ratio(a,P,13) for a in A]
        for x,b in enumerate(B):
            gap=[u-v for u,v in zip(ratio(b,Q,13),basic[x//m])]
            assert min(gap)>=0
            if min(field):
                r=obstruction(n,E,x//m,x%m)
                assert all((a>0)==(k>=r) for k,a in enumerate(gap))
            count+=len(gap)
    c,t=cumulants(n,1,base)
    d,u=cumulants(n,m,lift)
    cc=0
    for k in (1,3,5):
        for same in combinations_with_replacement(range(n),k):
            for x in range(n*m):
                assert d(x,same)>=c(x//m,same)
                cc+=1
    for f in c,t,d,u:f.cache_clear()
    return n*m,count,cc


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(94128)
    cases=[]
    for n,m,links,network in [
        (3,4,[(0,1),(1,2)],[]),
        (4,3,[(0,1),(0,2),(0,3)],[]),
        (5,3,[(2,3),(0,4)],[(0,1),(1,2),(2,0)]),
        (6,2,[(0,1),(1,2),(2,3),(3,4),(4,5)],[]),
        (6,2,[(1,4)],[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)])]:
        E=[(i,j,rng.randint(2,8),list(range(m))) for i,j in network]
        for a,(i,j) in enumerate(links):
            for k in range(2+a%3):
                p=list(range(m))
                if k==1:p=p[1:]+p[:1]
                if k>=2:rng.shuffle(p)
                E.append((i,j,rng.randint(2,8),p))
        cases.append(check(n,m,E))
    x,h,c=map(sum,zip(*cases))
    print("Weighted covers:",len(cases))
    print("Marked lifts:",x)
    print("High-field coefficients through order 13:",h)
    print("Mixed signed cumulants of orders 2, 4 and 6:",c)
    print("PASS")


if __name__=="__main__":main()
