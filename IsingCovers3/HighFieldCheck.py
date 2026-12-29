"""Exact finite polynomial tests for Eqs. (4)-(6) in HighField.md.
The variable in this file is t = w/4. Requires only the Python standard library.
"""
from fractions import Fraction as F
from itertools import product,combinations
from functools import lru_cache
from random import Random


def polynomial(p):
    p=list(p)
    while p and not p[-1]:p.pop()
    return tuple(p)

def add(*terms):
    t=[0]*max(map(len,terms),default=0)
    for p in terms:
        for i,x in enumerate(p):t[i]+=x
    return polynomial(t)

def shift(p,k=0,c=1):
    return polynomial([0]*k+[x*c for x in p])

def mult(p,q):
    t=[0]*(len(p)+len(q))
    for i,x in enumerate(p):
        for j,y in enumerate(q):t[i+j]+=x*y
    return polynomial(t)

def minus(p,q):return add(p,shift(q,c=-1))

def der(p):
    return polynomial(x*i for i,x in enumerate(p) if i)

@lru_cache(None)
def powers(n,odd):
    if n==0:return () if odd else (2,)
    if n==1:return (1,)
    return minus(powers(n-1,odd),shift(powers(n-2,odd),k=1))

def members(S):
    while S:
        x=S&-S
        yield x
        S^=x

def subsets(S):
    x=S
    while x:
        yield x
        x=(x-1)&S


def check(n,graph):
    # r=exp(-2J), kept as a rational number.
    full=(1<<n)-1
    es=[(1<<u,1<<v,F(r)) for u,v,r in graph]
    A=tuple(members(full))

    @lru_cache(None)
    def N(U,marks=0):
        # The moment numerator divided by lambda in the odd case.
        assert not marks&~U
        if not U:return (1,)
        k=U.bit_count()
        low=U&-U
        ans=()
        for S in subsets(U):
            size=S.bit_count()
            if 2*size<k or (2*size==k and not low&S):continue
            S=U^S
            h=S.bit_count()
            c=(-1)**((S&marks).bit_count())
            for a,b,r in es:
                if a&U and b&U and bool(a&S)!=bool(b&S):c*=r
            ans=add(ans,shift(powers(k-2*h,marks.bit_count()%2),h,c))
        return ans

    @lru_cache(None)
    def currents(U):
        # Parity states 0, odd, positive even, with the exponential removed.
        factor=2**(1+U.bit_count())    # 2^(1-|U|) * 4^|U|
        inside=[]
        ans={}
        for a,b,r in es:
            if a&U and b&U:
                inside.append((a,b,(r,(1-r*r)/2,(1-r)**2/2)))
            elif (a|b)&U:factor*=r
        for s in product(range(3),repeat=len(inside)):
            M=U&-U
            while M:
                old=M
                for t,(a,b,_) in zip(s,inside):
                    if t and M&(a|b):M|=a|b
                if M==old:break
            if M!=U:continue
            c=factor
            sources=0
            for k,(a,b,w) in zip(s,inside):
                if k==1:sources^=a|b
                c*=w[k]
            ans[sources]=ans.get(sources,0)+c
        return ans

    @lru_cache(None)
    def terms(x,u,v):
        rhs=()
        for U in subsets(full):
            if not (x&U and u&U) or v&U:continue
            b=currents(U).get(x^u,0)
            if b:
                V=full^U
                rhs=add(rhs,shift(mult(N(V),N(V,v)),U.bit_count(),b))
        return rhs

    P=N(full)
    assert P[0]==1
    for x in A:
        for u in A:
            C=minus(mult(P,N(full,x^u)),mult((1,-4),mult(N(full,x),N(full,u))))
            assert C==terms(x,u,0),(n,graph,x,u,C,terms(x,u,0))
    for u,v in combinations(A,2):
        L=()
        for x in A:
            g=minus(mult(P,N(full,x^u^v)),mult(N(full,x),N(full,u^v)))
            assert g==add(terms(x,u,v),terms(x,v,u)),(n,graph,x,u,v,g)
            L=add(L,g)
        E=N(full,u^v)
        assert L==shift(minus(mult(der(P),E),mult(der(E),P)),1,2)
    return n*n,n*n*(n-1)//2,n*(n-1)//2

def main():
    if not __debug__:raise RuntimeError("Use assertions")
    tests=[]
    rng=Random(130822)
    for n in range(2,7):
        for j in range(6):
            es=[]
            for _ in range(n+1+j%2):
                u,v=rng.sample(range(n),2)
                es.append((u,v,F(rng.randrange(1,8),7)))
            tests.append((n,es))
    stats=[check(n,e) for n,e in tests]
    print("exact polynomial tests on",len(tests),"graphs")
    for i,nums in enumerate(zip(*stats),4):
        print("equation",i,"checks",sum(nums))
    print("PASS")

if __name__=="__main__":
    main()

