"""Tests for PairedBranches.md. Every polynomial is in w/4.
Edge triples carry positive integer exp(2J). Python standard library.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import prod
from random import Random
from HighFieldCheck import powers,add,shift,mult,minus
from ReconnectionCheck import ratio,stats
from BundleTreesCheck import check


def rungtest(n,spine,rungs,fields):
    # The two copies at site i are 2*i and 2*i+1.
    # A rung is symmetric under exchanging its endpoints.
    N=2*n
    inner=[]
    for i,(a,b) in enumerate(rungs):
        if a>1:inner.append((2*i,2*i+1,a))
        if b>1:
            inner.extend([(2*i,N,b),(2*i+1,N,b)])
            N+=1
    E=inner+[(2*i+k,2*j+k,d) for i,j,d in spine for k in (0,1)]
    assert len(fields)==N
    def group(i):
        return (3<<(2*i)) | sum(1<<j for v,j,d in inner if v==2*i and j>=2*n)
    @lru_cache(None)
    def part(mask,mark=0,opposite=-1):
        bits=[i for i in range(N) if mask>>i&1]
        active=sum(fields[i] for i in bits)
        cuts=[(i,j,d) for i,j,d in E if mask>>i&1 and mask>>j&1]
        ans=()
        for s in range(1<<len(bits)):
            S=sum(1<<i for k,i in enumerate(bits) if s>>k&1)
            if S>mask^S:continue
            if opposite>=0 and (S>>(2*opposite))&3 not in (1,2):continue
            cur=prod(d for i,j,d in cuts if not ((S>>i)^(S>>j))&1)
            if (S&mark).bit_count()%2:cur=-cur
            if not bits:return (1,)
            r=sum(fields[i] for i in bits if S>>i&1)
            ans=add(ans,shift(powers(abs(active-2*r),False),min(r,active-r),cur))
        # Equal opposite-assignment weights. We summed both.
        return shift(ans,c=F(1,2)) if opposite>=0 else ans

    allsites=(1<<N)-1
    Z=part(allsites)
    tests=0
    for a in range(n):
        for b in range(a,n):
            direct=minus(part(allsites,(1<<(2*a))^(1<<(2*b))),
                         part(allsites,(1<<(2*a))^(1<<(2*b+1))))
            acc=()
            for U in range(1,1<<n):
                if not (U>>a&1 and U>>b&1):continue
                vertices=[i for i in range(n) if U>>i&1]
                edges=[e for e in spine if U>>e[0]&1 and U>>e[1]&1]
                total=0
                for typ in product((0,1,2),repeat=len(edges)):
                    parity=0
                    val=1
                    T=1<<a
                    for (i,j,d),k in zip(edges,typ):
                        val*=(d,F(d*d-1,2),F((d-1)**2,2))[k]
                        if k==1:parity^=(1<<i)^(1<<j)
                    if parity!=(1<<a)^(1<<b):continue
                    for _ in vertices:
                        for (i,j,d),k in zip(edges,typ):
                            if k and ((T>>i&1) or (T>>j&1)):T|=(1<<i)|(1<<j)
                    if T==U:total+=val
                total*=2**(len(vertices)+1)*prod(d for i,j,d in spine if ((U>>i)^(U>>j))&1)
                res=part(allsites^sum(group(i) for i in vertices))
                for i in vertices:
                    res=mult(res,part(group(i),0,i))
                acc=add(acc,shift(res,c=total))
            assert direct==acc
            assert min(ratio(acc,Z,18))>=0
            tests+=1
    return tests


def cactustest():
    rows=[]
    # Rotations act on sheets. Include a nonregular example to test the
    # coefficients beyond the transitive case as well.
    for n,m,arcs in [
        (3,4,[(0,1,0),(1,2,1),(2,0,0),(2,0,0)]),
        (4,3,[(0,1,0),(1,2,0),(2,0,1),(2,3,0),(2,3,1)]),
        (5,3,[(0,1,0),(1,2,0),(2,0,1),(2,3,0),(3,4,0),(4,2,2)]),
        (6,2,[(0,1,0),(1,2,0),(2,0,1),(2,3,0),(3,4,0),(4,5,0),(5,3,1)]),
        (5,3,[(0,1,0),(1,2,0),(2,0,1),(2,3,0),(3,4,0),(4,2,-1)])]:
        W=[(i,j,2+(2*k+3)%7,[(x+s)%m for x in range(m)] if s>=0 else [1,0,2])
           for k,(i,j,s) in enumerate(arcs)]
        rows.append(check(n,m,W))
    return tuple(map(sum,zip(*rows)))


def stopgap():
    # Replacing one link by two, with a loop at the fourth site removed.
    def calc(V):
        P,M=stats(5,[(2,4,8)]+[(i,j,2) for i,j in zip(V,V[1:]+V[:1])],[1]*5)
        return ratio(M[0],P,2)[2]/16
    a,b,c=map(calc,([], [0,2,3], [0,1,2,3]))
    assert c-b==F(-21,1024) and c-a==F(27,128)
    print("Extra intermediate comparison, order two:",c-b,"vs full gap",c-a)


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(1439)
    count=0
    for n in range(2,6):
        for k in range(4):
            spine=[(i,i+1,rng.randint(2,6)) for i in range(n-1)]
            if k%2:spine.append((0,n-1,3))
            if n==4 and k==3:spine.append((1,3,4))
            rungs=[(rng.randint(1,6),2 if (i+k)%3==0 else 1) for i in range(n)]
            fields=[1 if k%2 else (i+k)%2 for i in range(n) for j in range(2)]
            fields.extend([1 for a,b in rungs if b>1])
            count+=rungtest(n,spine,rungs,fields)
    print("Exact paired correlation polynomial identities:",count)
    print("Nonnegative correlation difference coefficients through order 18:",19*count)
    x,h,c=cactustest()
    print("Marked lifts:",x,"high-field coefficients:",h,"mixed signed cumulants:",c)
    stopgap()
    print("PASS")


if __name__=="__main__":main()
