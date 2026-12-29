"""Exact finite checks for TwistDescent.md.
At every step each angular pair is (denominator,numerator) of its tangent.
The weight d for agreement represents exp(2J)=d. All calculations are integral.
"""
from random import Random
from math import prod


def walsh(a):
    v=a.copy()
    k=1
    while k<len(v):
        for j in range(0,len(v),2*k):
            for i in range(j,j+k):
                v[i],v[i+k]=v[i]+v[i+k],v[i]-v[i+k]
        k*=2
    return v


def spin_sums(edges,t):
    n=len(t)
    out=[]
    for state in range(1<<n):
        w=prod(d if ((state>>i)^(state>>j))&1==0 else e
               for i,j,d,e in edges)
        a,b=w,0
        for i,(q,p) in enumerate(t):
            if (state>>i)&1:p=-p
            a,b=q*a-p*b,q*b+p*a
        out.append(a)
    return walsh(out)


def check(n,edges,rng):
    E=[(i,j,rng.randrange(2,17),1) for i,j in edges]
    t=[(1,0)]*n
    p=spin_sums(E,t)
    assert min(p[i] for i in range(len(p)) if i.bit_count()%2==0)>0
    remaining={i for i in range(len(p)) if i.bit_count()%2==0}
    tests=len(remaining)
    angles=list(range(n))
    rng.shuffle(angles)
    for i in angles[:-1]:
        t[i]=(3*n,rng.randrange(1,4))
        p=spin_sums(E,t)
        assert p[0]>0
        remaining={i for i in remaining if p[i]>0}
    last=angles[-1]
    t[last]=(0,1)
    slope=spin_sums(E,t)[0]
    assert slope<0
    t[last]=(-slope,p[0])
    p=spin_sums(E,t)
    assert p[0]==0
    assert all(p[i]<=0 for i in remaining)

    # Weaken one edge by tanh(delta)=1/(r*s) in the exact split.
    # Original agreement weight is d. A common scale is suppressed.
    i,j,d,_=E[0]
    r,s=13,19
    u,v=r*s+1,r*s-1
    e=[(i,j,d*v,u)]+E[1:]
    def shift(k):
        z=t.copy()
        for l,m,h in ((i,r,k),(j,s,-k)):
            q,a=t[l]
            z[l]=(m*q-h*a,m*a+h*q)
        return spin_sums(e,z)
    plus=shift(1)
    minus=shift(-1)
    assert all(a+b==2*u*v*c for a,b,c in zip(plus,minus,p))
    return tests


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    rng=Random(434887)
    graphs=[]
    for n in range(3,10):
        cycle=[(i,(i+1)%n) for i in range(n)]
        graphs.append((n,cycle))
        if n>=4:graphs.append((n,cycle+[(0,n//2)]))
        if n<=5:graphs.append((n,[(i,j) for i in range(n) for j in range(i)]))
    graphs.append((9,[(0,1),(1,2),(2,0),(1,3),(3,4),(4,1),
                      (2,5),(5,6),(6,2),(4,7),(7,8),(8,4)]))
    tests=sum(check(n,edges,rng) for n,edges in graphs for _ in range(5))
    print("Weighted boundary points:",len(graphs)*5)
    print("Even insertion first-zero tests:",tests)
    print("Split identities over all spin products:",tests*2)
    print("PASS")


if __name__=="__main__":main()
