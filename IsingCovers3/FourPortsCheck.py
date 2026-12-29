"""Independent spin enumeration and paired-component checks in FourPorts.md.
Activities are in z=exp(-2h), final series in w/4. Integer edge data d=exp(2J).
"""
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict
from random import Random
from math import prod
from HighFieldCheck import powers,add,shift,mult,minus
from ReconnectionCheck import ratio
from BundleTreesCheck import check


def cut(s,E):
    return prod(d for i,j,d in E if not ((s>>i)^(s>>j))&1)


def transfer(k,E,field):
    out=[]
    for pair in range(4):
        A=()
        for r in range(1<<k):
            j=sum(f for i,f in enumerate(field) if r>>i&1)
            A=add(A,shift((cut(4*r+pair,E),),j))
        out.append(A)
    return out


def poly(P,N,odd):
    v=P+(0,)*(N+1-len(P))
    assert all(v[N-i]==(-1)**odd*b for i,b in enumerate(v))
    return add(*(shift(powers(N-2*i,odd),i,F(w,2) if N==2*i else w)
                 for i,w in enumerate(v) if 2*i<=N))


def components(n,E,x):
    # Occupied component sizes and parities. Each chosen edge contributes
    # d*sinh(2J) or d*(cosh(2J)-1), including the normalization d.
    for U in range(1,1<<n):
        if not U>>x&1:continue
        inner=[a for a in E if U>>a[0]&1 and U>>a[1]&1]
        outside=prod(d for i,j,d in E if ((U>>i)^(U>>j))&1)
        sums=defaultdict(int)
        for choices in product(range(3),repeat=len(inner)):
            parity=1<<x
            value=2*outside
            R=1<<x
            for (i,j,d),r in zip(inner,choices):
                value*=(d,F(d*d-1,2),F((d-1)**2,2))[r]
                if r==1:parity^=(1<<i)^(1<<j)
            for _ in range(n):
                for (i,j,d),r in zip(inner,choices):
                    if r and ((R>>i&1) or (R>>j&1)):R|=(1<<i)|(1<<j)
            if R==U:sums[parity]+=value
        yield U,sums


def compare(m,n,E,field,T,Nt,k=14,probe=False):
    ports=(1<<m)-1
    N=sum(field)+m*Nt
    def loss(U):
        return sum(f for i,f in enumerate(field) if U>>i&1)
    links=[]
    for step in (0,1):
        row=[]
        for s in range(1<<m):
            R=(1,)
            for i in range(m):
                pair=(s>>i&1)+2*(s>>((i+step)%m)&1)
                R=mult(R,T[pair])
            row.append(R)
        links.append(row)

    Z=[(),()]
    M=[[() for _ in range(n)] for i in range(2)]
    for s in range(1<<n):
        w=cut(s,E)
        q=loss(s)
        for j in range(2):
            R=shift(links[j][s&ports],q,w)
            Z[j]=add(Z[j],R)
            for x in range(n):M[j][x]=add(M[j][x],shift(R,c=(-1)**((s>>x)&1)))
    denominator=poly(mult(*Z),2*N,False)

    cache={}
    def part(U,parity):
        key=(U,parity)
        if key in cache:return cache[key]
        rows=[]
        rest=[a for a in E if not ((U>>a[0])|(U>>a[1]))&1]
        for j in range(2):
            sums=defaultdict(tuple)
            for s in range(1<<n):
                if s&U&~ports:continue
                pair=s&U
                sums[pair]=add(sums[pair],shift(links[j][s&ports],loss(s&~U),cut(s,rest)))
            rows.append(sums)
        whole=add(*(shift(mult(A,rows[0][(U&ports)^s]),c=(-1)**((s&parity).bit_count()))
                    for s,A in rows[1].items()))
        whole=shift(whole,loss(U),2**((U&~ports).bit_count()))
        cache[key]=whole
        return whole

    for x in range(n):
        direct=minus(mult(M[1][x],Z[0]),mult(M[0][x],Z[1]))
        total=()
        for U,sums in components(n,E,x):
            for p,c in sums.items():
                if p&~ports:continue
                whole=part(U,p)
                total=add(total,shift(whole,c=c))
        assert total==direct
        assert min(ratio(poly(total,2*N,True),denominator,k))>=0
    for key,val in cache.items():
        terms=ratio(poly(val,2*N,True),denominator,k)
        if min(terms)<0:
            if probe:return (key,terms.index(min(terms)),min(terms))
            raise AssertionError((key,terms))
    if probe:return None
    return n,len(cache),sum(bool(p) for p in cache.values())


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    rng=Random(51140)
    results=[]
    networks=[(0,[(0,1,3)],[]),
              (1,[(0,2,2),(1,2,7)],[1]),
              (2,[(0,2,5),(2,3,3),(1,3,2),(1,2,4)],[1,0]),
              (2,[(0,2,3),(0,3,4),(1,3,4),(1,2,2),(2,3,2)],[1,1])]
    for m in [2,3,4]:
        n=m+1
        for k,D,h in networks:
            T=transfer(k,D,h)
            for i in range(3):
                E=[(u,n-1,rng.randint(2,8)) for u in range(m)]
                E.extend((a,b,rng.randint(2,6)) for a,b in combinations(range(m),2)
                         if rng.random()<.4)
                f=[[1]*n,[j%2 for j in range(n)],[0]*m+[1]][i]
                results.append(compare(m,n,E,f,T,sum(h)))
    roots,num,nz=map(sum,zip(*results))
    print("Reconnection instances:",len(results),"root numerator identities:",roots)
    print("Distinct component and parity cases tested:",num,"nonzero:",nz)
    print("Coefficients checked through degree 14:",15*(roots+num))
    p=list(range(4))
    q=[1,2,3,0]
    r=[0,3,2,1]
    E=[(0,1,4,p),(1,2,3,p),(2,0,2,q),(2,3,3,p),(2,3,5,r)]
    print("Four-sheeted cover (lifts, high-field comparisons, cumulants):",check(4,4,E))
    print("PASS")


if __name__=="__main__":main()
