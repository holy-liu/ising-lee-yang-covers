"""Exact identities for ThreeSheets.md. Each edge carries d=exp(2J).
The marked copy of D uses consecutive labels 0,...,n-1. The m centres
are the last m vertices, with incidence row i determining each matching.
"""
from fractions import Fraction
from itertools import product
from random import Random
from HighFieldCheck import add,minus,shift,mult,subsets
from ReconnectionCheck import ratio
from ExplorationCheck import enumerator


def compare(n,m,internal,links,fields,root):
    G=internal+[(i,n,d) for i,d,p in links]
    H=[(i+n*a,j+n*a,d) for i,j,d in internal for a in range(m)]
    H.extend((i+n*a,m*n+p[a],d) for i,d,p in links for a in range(m))
    wH=fields[:n]*m+fields[n:]*m
    full=(1<<(n+1))-1
    wide=(1<<(n*m+m))-1
    P=enumerator(G,fields)
    Q=enumerator(H,wH)
    x=1<<root
    direct=minus(mult(Q(wide,x),P(full)),mult(Q(wide),P(full,x)))
    check=()
    used=[0,0,0]
    for U in subsets((1<<n)-1):
        if not x&U:continue
        choices=[]
        scalar=1<<(U.bit_count()+1)
        for i,j,d in internal:
            a,b=1<<i,1<<j
            if U&a and U&b:choices.append((a,b,0,d))
            elif U&(a|b):scalar*=d
        for i,d,p in links:
            if U>>i&1:choices.append((1<<i,0,1<<(n*m+p[0]),d))
        sums={}
        for word in product(range(3),repeat=len(choices)):
            occupied=x
            while True:
                v=occupied
                for tag,(a,b,_,_) in zip(word,choices):
                    if tag and (a|b)&occupied:occupied|=a|b
                if occupied==v:break
            if occupied!=U:continue
            factor=scalar
            parity=x
            tgt=0
            for tag,(a,b,c,d) in zip(word,choices):
                if tag==0:factor*=d
                else:
                    tgt|=c
                    if tag==1:
                        factor*=Fraction(d*d-1,2)
                        parity^=a|b
                    else:factor*=Fraction((d-1)**2,2)
            if parity:continue
            assert 1<=tgt.bit_count()<=3
            sums[tgt]=sums.get(tgt,0)+factor
        A=full^U
        B=wide^U
        for tgt,coef in sums.items():
            k=tgt.bit_count()
            used[k-1]+=1
            block=()
            for j in subsets(tgt):
                if j.bit_count()==1:
                    block=add(block,minus(mult(Q(B,j),P(A)),mult(Q(B),P(A,1<<n))))
            if k==2:
                block=add(block,mult(minus(Q(B),Q(B,tgt)),P(A,1<<n)))
            if k==3:
                block=()
                for j in [0,*subsets(tgt)]:
                    if j.bit_count()%2:block=add(block,mult(Q(B,j),P(A)))
                    else:block=minus(block,mult(Q(B,j),P(A,1<<n)))
                var=minus(mult(P(A),P(A)),mult((1,-4),mult(P(A,1<<n),P(A,1<<n))))
                pinned=shift(mult(var,mult(P(full),P(full,1<<n))),c=2)
                assert block==pinned
            check=add(check,shift(block,sum(fields[i] for i in range(n) if U>>i&1),
                                  coef/(1<<k)))
    assert direct==check
    gap=ratio(check,mult(P(full),Q(wide)),18)
    assert min(gap)>=0
    if min(fields)==1 and any(gap):
        lead=next(i for i,a in enumerate(gap) if a)
        assert min(gap[lead:])>0
    assert min(ratio(mult(P(full),mult(P(full),P(full))),Q(wide),18))>=0
    P.cache_clear()
    Q.cache_clear()
    return used


def four(d):
    # Four parallel edges. Only the three weak matches are contacted.
    n=4
    labels=[3,d,d,d]
    G=[(0,1,u) for u in labels]
    H=[(j,n+(i+j)%n,u) for i,u in enumerate(labels) for j in range(n)]
    P=enumerator(G,[1]*2)
    Q=enumerator(H,[1]*8)
    sel=224
    block=()
    for j in [0,*subsets(sel)]:
        if j.bit_count()%2:block=add(block,mult(Q(254,j),P(2)))
        else:block=minus(block,mult(Q(254,j),P(2,2)))
    # Conversion from the variable w/4 to w
    # Restore the two deleted edge-weight normalizers, exp(sum J) each.
    return (3*d**3)*ratio(shift(block,1),mult(P(3),Q(255)),13)[13]/4**13


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(401998)
    cases=[]
    for n in (1,2,3,4):
        for k in range(6):
            edges=[(i,i+1,rng.randrange(2,7)) for i in range(n-1)]
            if n>2 and k%2:edges.append((0,n-1,rng.randrange(2,7)))
            links=[]
            for i in range(max(3,n+1)):
                p=[j for j in range(3) if j!=i%3]
                rng.shuffle(p)
                links.append((i%n,rng.randrange(2,9),[i%3]+p))
            fields=[1]*(n+1) if k<3 else [rng.randrange(2) for i in range(n+1)]
            cases.append(compare(n,3,edges,links,fields,rng.randrange(n)))
    print("Three-sheet polynomial identities:",len(cases))
    print("One-, two- and three-target terms:",*map(sum,zip(*cases)))
    print("Root and ratio coefficients through order 18:",38*len(cases))
    assert four(1)==Fraction(-26,3**13)
    print("Four-sheet isolated term at zero weak coupling:",four(1))
    for b in (100,1000,10000):
        c=four(Fraction(b+1,b))
        if c<0:
            print("Negative four-sheet term for exp(2J) =",Fraction(b+1,b))
            print("Coefficient at order 13:",c)
            break
    else:raise AssertionError("Check small coupling")
    print("PASS")


if __name__=="__main__":main()
