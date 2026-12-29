"""Exact integer checks for PinnedPhase.md.
The real part of the field at i is encoded by exp(2h_i), the angle
by its tangent. Positive spin-independent factors are suppressed.
"""
from random import Random
from itertools import product
from math import prod
from HighFieldCheck import add,shift,mult,minus


def cmul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c


def partition(n,edges,weights,slopes,lift):
    m=2 if lift else 1
    R=I=0
    es=[(1<<(m*i+a),1<<(m*j+(a^s if lift else 0)),d)
        for i,j,d,s in edges for a in range(m)]
    for signs in range(1<<(m*n)):
        z=prod(d for i,j,d in es if bool(signs&i)==bool(signs&j))
        p=(z,0)
        for i in range(n*m):
            h=weights[i//m]
            t=slopes[i//m]
            p=cmul(p,(32*h,h*t) if (signs>>i)&1 else (32,-t))
        R+=p[0]
        I+=p[1]
    return R,I


def phases(rng):
    total=0
    for n in range(2,6):
        for r in range(12):
            edges=[(j,(j+1)%n,rng.randrange(2,9),int(j==n-1))
                   for j in range(n)]
            # All negative cycles meet the last edge.
            for k in range(r%3):
                u,v=rng.sample(range(n),2)
                edges.append((u,v,rng.randrange(2,9),0))
            w=[rng.randint(1,6) for j in range(n)]
            w[0]=rng.randint(2,6)
            t=[1]*n
            # The field factors are h*(32+i) and 32-i.
            a,b=partition(n,edges,w,t,False)
            c,d=partition(n,edges,w,t,True)
            assert a>0 and b>0 and c>0 and d>0
            assert (a*a-b*b)*d-2*a*b*c>0
            total+=1
    return total


def ring(rng,n,m):
    # Split site 0 into terminals 0 and n-1. Weight the left terminal once.
    es=[(j,j+1,rng.randrange(2,7)) for j in range(n-1)]
    if n>=4:
        es.append((0,n-2,rng.randrange(2,7)))
    if n>=5:
        es.append((1,n-1,rng.randrange(2,7)))
    # Each entry is an activity polynomial. At a negative spin insert x.
    def zero():return [[(),()],[(),()]]
    T=zero()
    A=[zero() for i in range(n-1)]
    for spins in product(range(2),repeat=n):
        i,j=spins[0],spins[-1]
        v=prod(d for x,y,d in es if spins[x]==spins[y])
        a=shift((v,),sum(spins[:-1]))
        T[i][j]=add(T[i][j],a)
        for k in range(n-1):
            A[k][i][j]=add(A[k][i][j],shift(a,c=1-2*spins[k]))
    f=add(T[0][0],T[1][1])
    p=minus(mult(T[0][0],T[1][1]),mult(T[0][1],T[1][0]))
    def mul(U,V):
        return [[add(*(mult(U[i][k],V[k][j]) for k in range(2)))
            for j in range(2)] for i in range(2)]
    def trace(U):return add(U[0][0],U[1][1])
    def divides(x):
        while len(x)>=len(f):
            assert x[-1]%f[-1]==0
            x=minus(x,shift(f,len(x)-len(f),x[-1]//f[-1]))
        assert not x
    R=[[(1,),()],[(),(1,)]]
    count=0
    for length in range(1,m+1):
        U=mul(T,R)
        if length%2:
            divides(trace(U))
        else:
            for B in A:
                # Differentiate the determinant using the spin insertion.
                dp=minus(mult(f,trace(B)),trace(mul(T,B)))
                divides(minus(shift(mult(p,trace(mul(B,R))),c=2),
                              mult(trace(U),dp)))
                count+=1
        R=U
    return count


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(81254)
    print("Strict double-cover phase inequalities:",phases(rng))
    print("Even-length marked determinant identities modulo the base:",
          sum(ring(rng,n,12) for n in range(3,9) for i in range(4)))
    print("PASS")
if __name__=="__main__":main()
