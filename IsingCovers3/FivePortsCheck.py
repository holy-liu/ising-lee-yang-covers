"""Exact checks of the arm inequality, five-point comparison and a negative
individual six-point term. See FivePorts.md. Requires only the standard library.
"""
from fractions import Fraction as F
from random import Random
from itertools import combinations
from HighFieldCheck import mult,minus,add,shift
from ReconnectionCheck import stats,ratio
from ExplorationCheck import enumerator
from FourPortsCheck import compare,transfer


def arms(k,links,inside,core,fields):
    # Sites 0,1 at the outside ends, 2 on the remaining core and 3 in the middle.
    edge=core.copy()
    for n,(l,r) in enumerate(((0,3),(3,1))):
        ids=[l,r]+[4+n*k+i for i in range(k)]
        edge.extend((ids[a],ids[b],d) for a,b,d in links)
    f=fields+[0]+inside*2
    loop=[(max(i-1,0),max(j-1,0),d) for i,j,d in links]
    m=enumerator(loop,[0]+inside)
    p=enumerator(edge,f)
    S=(1<<len(f))-1
    B=(1<<(k+1))-1
    den=mult(p(S),m(B))
    for x in range(3):
        val=minus(mult(p(S,1<<x),m(B)),mult(m(B,1),p(S,(1<<x)|8)))
        assert min(ratio(val,den,20))>=0
    m.cache_clear();p.cache_clear()


def six():
    t=F(4,3)
    O=[(0,2,t),(2,4,t)]
    fields=[0,1]*3
    U=0b010101
    P,M=stats(6,O,fields)
    Q,N=stats(6,O+[(i,(i+1)%6,t) for i in range(6)],fields)
    assert P[1:]==() and -Q[1]/4/Q[0]==F(3,40)
    # Sum the alternating selected spins directly for all eight residual words.
    for w in range(64):
        if w&U:continue
        val=0
        for s in range(64):
            if s&~U:continue
            a=s|w
            c=sum(1 for i in range(6) if ((a>>i)^(a>>((i+1)%6)))&1)
            val+=t**(9-c)*(-1)**s.bit_count()
        expected=((t*t-1)*t)**3*(1 if w==0 else -1 if w==42 else 0)
        assert val==expected
    # With the first coefficient normalized to one.
    h=ratio((1,-1), (1,F(-3,10)),8)
    assert h[1]/4==F(-7,40)
    for x in range(6):
        assert min(u-v for u,v in zip(ratio(N[x],Q),ratio(M[x],P)))>=0
    print("Alternating term normalized coefficient of w:",h[1]/4)
    print("Full six-port differences through degree 18: nonnegative")


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(857990)
    choices=[
        (1,[(0,2,2),(1,2,4)],[1]),
        (2,[(0,2,3),(2,3,2),(1,3,7)],[1,1]),
        (3,[(0,2,11),(2,3,13),(1,3,17),(3,4,3)],[1,1,1]),
        (2,[(0,2,2),(0,3,3),(1,3,7),(1,2,4),(2,3,2)],[1,0]),
        (3,[(0,2,2),(1,2,8),(1,3,2),(2,4,3),(3,4,4)],[1,1,0])]
    for k,D,b in choices:
        for _ in range(10):
            core=[(a,c,rng.randint(2,6)) for a,c in combinations(range(3),2)
                  if rng.random()<.76]
            arms(k,D,b,core,[rng.randrange(2) for i in range(3)])
    print("Two-contact arm comparisons:",len(choices)*30,"through degree 20")
    out=[]
    for k,D,b in choices:
        for f in ([1]*5,[0,1,0,1,1]):
            core=[(0,2,5),(1,3,2),(2,3,7),(2,4,4),(0,1,3)]
            out.append(compare(5,5,core,f,transfer(k,D,b),sum(b)))
    x,c,v=map(sum,zip(*out))
    print("Five-port direct numerator identities:",x)
    print("Component reductions:",c,"nonzero:",v)
    print("Coefficients checked through degree 14:",(c+x)*15)
    six()
    print("PASS")


if __name__=="__main__":main()
