"""Branch identities in BlockCovers.md. Integer spin sums vs independent current sums.
The root is vertex zero. Boundary spins are prescribed, with no boundary field.
An edge of the two copies is weighted by a = exp(2J) for agreement and one otherwise.
Interior plus spins have weight z_i and minus spins have weight one.
"""
from functools import lru_cache
from itertools import product,combinations
from math import prod
from fractions import Fraction
from random import Random

def check(n,E,z):
    V=(1<<n)-1
    @lru_cache(None)
    def moments(S):
        # A common denominator 2^len(E) clears parity factors.
        if not S:return 0
        inner=[(a,b,k,r) for a,b,k,r in E if (1<<a)&S and (1<<b)&S]
        outside=prod(k for a,b,k,r in E if bool((1<<a)&S)!=bool((1<<b)&S))
        # d(U) in the normalization of the two Ising copies
        weight=(1<<(S.bit_count()+1))*prod(z[i] for i in range(n) if S>>i&1)*outside
        total=0
        for choices in product(range(3),repeat=len(inner)):
            odd=0
            sign=0
            occupied=[]
            factor=1
            for (a,b,k,r),t in zip(inner,choices):
                if t:
                    occupied.append((1<<a)|(1<<b))
                    if t==1:
                        odd^=(1<<a)|(1<<b)
                        sign^=r
                factor*=(2*k,k*k-1,(k-1)**2)[t]
            if odd or not sign:continue
            grow=S&-S
            prev=0
            while prev!=grow:
                prev=grow
                for c in occupied:
                    if grow&c:grow|=c
            if grow==S:total+=factor
        return Fraction(weight*total,1<<len(inner))

    @lru_cache(None)
    def spin(S,twisted,L,R):
        result=0
        interior=[i for i in range(1,n) if S>>i&1]
        es=[e for e in E if S>>e[0]&1 and S>>e[1]&1]
        for data in product(range(4),repeat=len(interior)):
            a=[0]*n
            a[0]=L+2*R
            W=1
            for i,t in zip(interior,data):
                a[i]=t
                W*=z[i]**t.bit_count()
            for i,j,k,r in es:
                x=a[i]
                y=a[j]
                if twisted and r:y=(y>>1)+2*(y%2)
                W*=k**(2-(x^y).bit_count())
            result+=W
        return result

    support={S:q for S in range(1,V+1) if (q:=moments(S))}
    # Divide out the boundary disagreement after computing d, not in spin().
    def families(S,val,count,cut):
        yield S,val,count
        for T,q in support.items():
            if T<=cut or T&S:continue
            crossing=prod(k for i,j,k,r in E
                          if ((S>>i&1) and (T>>j&1)) or ((S>>j&1) and (T>>i&1)))
            # An edge joining two components was counted as crossing twice.
            yield from families(S|T,val*q/crossing,count+1,T)
    terms=list(families(0,Fraction(1),0,0))
    for L,R in product(range(2),repeat=2):
        for twist in (False,True):
            result=0
            for S,val,c in terms:
                if S&1:
                    if L==R:continue
                    val/=2  # one prescribed q sign
                if not twist and c%2:val=-val
                result+=val*spin(V^S,twist,L,R)
            assert result==spin(V,not twist,L,R),(n,E,z,L,R,twist,result)
    return 8,max(c for S,q,c in terms)

def main():
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    rng=Random(111557)
    total=0
    checks={}
    for n,pairs,runs in [
        (3,[(0,1),(1,2),(0,2),(1,2)],14),
        (4,list(combinations(range(4),2)),14),
        (5,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2)],12),
        (5,[(1,2),(1,2),(0,3),(3,4),(3,4),(1,4)],10),
        (6,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(2,3),(1,4)],8),
        (6,[(0,1),(0,1),(2,3),(2,3),(4,5),(4,5),(1,2),(3,4)],4)]:
        for it in range(runs):
            E=[(a,b,rng.randrange(2,9),rng.randrange(2) if it else int(i%2==0))
               for i,(a,b) in enumerate(pairs)]
            z=[1]+[rng.randrange(1,11) for i in range(n-1)]
            count,k=check(n,E,z)
            total+=count
            checks[k]=checks.get(k,0)+count
    print("Fixed-spin forward and inverse identities:",total)
    print("By maximum number of selected components:",sorted(checks.items()))
    print("PASS")
if __name__=="__main__":main()
