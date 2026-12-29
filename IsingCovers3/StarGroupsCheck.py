"""Exact polynomial checks for StarGroups.md.
An edge label d stands for exp(J)=d. Integer agreement weights are d**2.
Polynomials in w/4 are divided by (2 cosh h) for each unit of field.
"""
from functools import lru_cache
from math import prod
from random import Random
from itertools import combinations
from HighFieldCheck import add,shift,mult,minus,subsets
from ReconnectionCheck import stats,ratio


def check(n,E,A,B,fields):
    V=(1<<n)-1
    def active(S):
        return [i for i in range(n) if S>>i&1]
    def edges(S):
        return [(i,j,d) for i,j,d in E if (S>>i)&(S>>j)&1]
    @lru_cache(None)
    def P(S):
        return prod(d for i,j,d in edges(S))
    def scale(F,S):
        return prod(F[i] for i in active(S))
    def cut(S,T):
        return P(S|T)//P(S)//P(T)
    def star(S,F=None):
        a=active(S)
        if not a and F is None:return (1,)
        base=[(a.index(i),a.index(j),d*d) for i,j,d in edges(S)]
        w=[fields[i] for i in a]
        if F is None:return stats(len(a),base,w)[0]
        base.extend((len(a),j,F[i]**2) for j,i in enumerate(a) if F[i]>1)
        p,m=stats(len(a)+1,base,w+[0])
        return p,m[-1]
    def split():
        ed=[(i+k,j+k,d*d) for i,j,d in E for k in (0,n)]
        for i in range(n):
            if A[i]>1:ed.append((i,2*n,A[i]**2))
            if B[i]>1:ed.append((n+i,2*n,B[i]**2))
        p,m=stats(2*n+1,ed,fields*2+[0])
        return p,m[-1]
    def difference(X,Y):
        p,a=X
        q,b=Y
        return minus(mult(a,q),mult(b,p))
    def one(F,G):
        # Deconvolution on the sites with forced disagreement, using
        # the final formula of Section 3. Store 4 times the scaled c_U.
        c={}
        Q={0:1}
        total=()
        wide=star(V,G)
        low=None
        for U in range(1,V+1):
            R=0
            Q[U]=0
            for M in [0,*subsets(U)]:
                wt=prod(d**4 for i,j,d in edges(U) if not (((M>>i)^(M>>j))&1))
                a,b=scale(F,M),scale(F,U^M)
                u,v=scale(G,M),scale(G,U^M)
                R+=wt*(a**4-b**4)*(u*u-v*v)
                Q[U]+=wt*u*u
            for T in subsets(U):
                if T!=U:
                    C=U^T
                    R-=c[T]*Q[C]*(cut(T,C)*scale(F,C))**2
            c[U]=R
            assert R>=0
            if not R:continue
            C=V^U
            k=sum(fields[i] for i in active(U))
            coeff=R*(cut(U,C)*scale(F,C))**2
            inner=mult(star(C),difference(wide,star(C,G)))
            total=add(total,shift(inner,k,coeff))
            if low is None or k<low:low=k
        return total,low,sum(a>0 for a in c.values())
    X=star(V,[a*b for a,b in zip(A,B)])
    Y=split()
    H,k,p=one(A,B)
    K,l,q=one(B,A)
    assert shift(difference(Y,X),c=4)==add(H,K)
    gap=ratio(difference(Y,X),mult(X[0],Y[0]),20)
    assert min(gap)>=0
    if min(fields)==1:
        assert k==l
        if k is not None:
            assert not any(gap[:k]) and min(gap[k:])>0
    return p+q


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(18755)
    ntests=0
    positive=0
    for n in range(1,7):
        for trial in range(9):
            E=[(i,j,rng.randint(2,5)) for i,j in combinations(range(n),2)
               if j==i+1 or rng.random()<.38]
            A=[rng.randint(2,5) if i==0 or rng.random()<.45 else 1 for i in range(n)]
            B=[rng.randint(2,4) if i==n-1 or rng.random()<.4 else 1 for i in range(n)]
            if trial==0:A,B=[2]+[1]*(n-1),[1]*(n-1)+[3]
            fields=[1]*n if trial%3!=2 else [rng.randint(0,1) for i in range(n)]
            positive+=check(n,E,A,B,fields)
            ntests+=1
    print("Three-replica polynomial identities:",ntests)
    print("Strictly positive current weights:",positive)
    print("Rooted coefficients through order 20:",21*ntests)
    print("PASS")


if __name__=="__main__":main()
