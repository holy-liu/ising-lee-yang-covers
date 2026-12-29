"""Exact finite checks for OppositePins.md and CycleSpins.md."""
from fractions import Fraction as F
from random import Random
from itertools import product
from math import prod
from HighFieldCheck import add,minus,mult,shift,powers
from ReconnectionCheck import ratio

def path(weights,edges):
    # Product of restricted spin polynomials in the minority activity.
    g=[0]*(sum(weights)+1)
    z=[0]*len(g)
    for s in product([0,1],repeat=len(weights)):
        w=prod(k for i,k in enumerate(edges) if s[i]==s[i+1])
        deg=sum(i*j for i,j in zip(s,weights))
        if s[0]==0 and s[-1]==1:g[deg]+=w
        z[deg]+=w
    n=sum(weights)
    def even(c):
        m=len(c)-1
        assert c==c[::-1]
        return add(*(shift(powers(m-2*i,False),i,F(x,2 if 2*i==m else 1))
                    for i,x in enumerate(c) if 2*i<=m))
    P=even(z)
    B=[sum(g[j]*g[n-i+j] for j in range(n+1) if 0<=n-i+j<=n)
       for i in range(2*n+1)]
    assert min(ratio(even(B),mult(P,P),24))>=0
    # Check the structure of the mixed boundary numerator.
    assert len(even(B))<=n+1

def mm(T,U):
    return [[sum(T[i][k]*U[k][j] for k in range(2))
             for j in range(2)] for i in range(2)]
def tr(T):return T[0][0]+T[1][1]
def transpose(T):return [list(c) for c in zip(*T)]
def det(T):return T[0][0]*T[1][1]-T[0][1]*T[1][0]
def doub(T):return 2*(T[0][0]*T[1][1]+T[0][1]*T[1][0])
def C(T,U):
    return sum((-1)**(i+j)*T[i][j]*U[i][j] for i in range(2) for j in range(2))
def transfer(T,U,n):
    K=mm(T,transpose(U))
    Z=tr(K)
    d=F(det(K),Z**2)
    A=F(det(T)*doub(U),Z**2)
    B=F(det(U)*doub(T),Z**2)
    c=F(C(T,U),Z)
    f={-1:F(0),0:F(1)}
    L,R=[T],[U]
    for k in range(1,n+1):
        L.append(mm(K,L[-1]))
        R.append(mm(transpose(K),R[-1]))
        f[k]=f[k-1]-d*f[k-2]
    count=0
    for k in range(n):
        for l in range(n-k):
            m=k+l+1
            t=f[m]-d*f[m-2]
            assert f[k+l]==f[k]*f[l]-d*f[k-1]*f[l-1]
            assert f[k+l-1]==f[k-1]*f[l]+f[k]*f[l-1]-f[k-1]*f[l-1]
            weights=[[L[k][i][j]*R[l][i][j] for j in range(2)] for i in range(2)]
            assert sum(map(sum,weights))==Z**m*t
            for p in (0,1):
                one=sum((-1)**ij[p]*T[ij[0]][ij[1]]*U[ij[0]][ij[1]] for ij in product(range(2),repeat=2))
                many=sum((-1)**ij[p]*weights[ij[0]][ij[1]] for ij in product(range(2),repeat=2))
                assert many==one*Z**(m-1)*f[m-1]
            assert f[m-1]*c-F(C(L[k],R[l]),Z**m)-(f[m-1]-t)==(
                (A-2*d)*f[k-1]*f[l]+(B-2*d)*f[k]*f[l-1]+2*d*(1-c)*f[k-1]*f[l-1])
            count+=1
    return count

def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    rng=Random(761030)
    cnt=0
    for n in range(2,11):
        for i in range(30):
            path(([1]*n if not i%5 else [rng.randrange(4) for _ in range(n)]),
                 [rng.randrange(1,14) for _ in range(n-1)])
            cnt+=1
    print("Opposite boundary probability products through degree 24:",cnt)
    def table():return [[rng.randrange(1,30) for j in range(2)] for i in range(2)]
    print("Two-pole transfer identities including both marks:",sum(transfer(table(),table(),16) for _ in range(22)))
    print("PASS")
if __name__=="__main__":main()
