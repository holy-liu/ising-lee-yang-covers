"""Independent integral checks for FourReplicas.md.
Z[s] is a zero-field numerator with the product of spins on mask s.
"""
from itertools import combinations,product
from random import Random
from math import prod
from TwistDescentCheck import spin_sums


def local():
    # Recover the axis and even-sign states from the four spins.
    seen=set()
    for a,b,c,d in product((-1,1),repeat=4):
        P=(a+b+c+d,a+b-c-d,a-b+c-d,-a+b+c-d)
        assert all(z%2==0 for z in P)
        s,t,u,v=[z//2 for z in P]
        X=(s,t,u,v)
        seen.add(X)
        assert (s+t+u-v,s+t-u+v,s-t+u+v,s-t-u-v)==(2*a,2*b,2*c,2*d)
        if all(X):
            assert prod(X)==1 and a*b==s*t
        else:
            j=next(i for i,r in enumerate(X) if r)
            assert X[j]**2==4 and a*b==(-1)**(j//2)
    assert len(seen)==16


def derivatives(Z,marks,signs):
    # Real part of the 2k-fold product of (1+i*sign) in the first
    # copy and (1-i*sign) in the second. Use powers of exp(i*pi/4).
    k=len(marks)
    values=[0]*len(Z)
    for subset in range(1<<k):
        angle=0
        u=v=0
        for j,(t,d) in enumerate(zip(marks,signs)):
            if (subset>>j)&1:
                u^=1<<t
                angle+=d
            else:
                v^=1<<t
                angle-=d
        factor=(1,0,-1,0)[(angle//2)%4]*(1<<(k//2))
        if not factor:continue
        for S in range(len(Z)):
            if S.bit_count()%2==0:values[S]+=factor*Z[S^u]*Z[S^v]
    assert all(values[S]*Z[0]**2>=values[0]*Z[S]**2 for S in range(len(Z)))
    return len(Z)//2


def fourth(Z,A):
    i,j,k,l=[1<<s for s in A]
    def num(S):
        return (Z[S^i^j]*Z[S^k^l]+Z[S^i^k]*Z[S^j^l]+
                Z[S^i^l]*Z[S^j^k]-Z[S]*Z[S^i^j^k^l])
    for S in range(len(Z)):
        if S.bit_count()%2==0:assert num(S)*Z[0]**2>=num(0)*Z[S]**2
    return len(Z)//2


def boundary(n,E,rng):
    # Exactly five active vertices, including a last vertex where
    # the ordinary zero is solved for in its tangent.
    active=rng.sample(range(n),5)
    t=[(1,0)]*n
    candidates={i for i in range(1<<n) if i.bit_count()%2==0}
    for j in active[:-1]:
        t[j]=(17,rng.randrange(1,6))
        U=spin_sums(E,t)
        assert U[0]>0
        candidates={i for i in candidates if U[i]>0}
    j=active[-1]
    t[j]=(0,1)
    v=spin_sums(E,t)[0]
    assert v<0
    t[j]=(-v,U[0])
    last=spin_sums(E,t)
    assert last[0]==0 and all(last[i]<=0 for i in candidates)
    return 1<<(n-1)


def main():
    if not __debug__:raise RuntimeError("Enable assertions")
    local()
    rng=Random(66442)
    tests=c4=c5=0
    for n in range(4,9):
        for r in range(5):
            E=[(i,(i+1)%n,rng.randrange(2,13),1) for i in range(n)]
            for k in range(r+2):
                i,j=rng.sample(range(n),2)
                E.append((i,j,rng.randrange(2,9),1))
            Z=spin_sums(E,[(1,0)]*n)
            for A in combinations(range(n),4):
                c4+=fourth(Z,A)
            for k in range(2,11,2):
                for h in range(3):
                    marks=[rng.randrange(n) for _ in range(k)]
                    signs=[rng.choice((-1,1)) if h else 1 for _ in range(k)]
                    tests+=derivatives(Z,marks,signs)
                    if k==4:c4+=fourth(Z,marks)
            if n>=5:c5+=boundary(n,E,rng)
    print("Local four-spin states:",16)
    print("Coefficient tests, degrees 2 through 10:",tests)
    print("Fourth cumulant comparisons:",c4)
    print("Five-angle first-zero tests:",c5)
    print("PASS")


if __name__=="__main__":main()
