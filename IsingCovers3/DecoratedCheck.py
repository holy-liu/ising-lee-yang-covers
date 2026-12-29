"""Exact checks for Decorated.md, using independent tree recursion.
Each site has a number of field units. A bond of weight d means exp(2J)=d.
All univariate polynomials here have integer coefficients.
"""
from HighFieldCheck import powers,add,mult,shift
from ReconnectionCheck import ratio
from random import Random


def product(xs):
    p=(1,)
    for x in xs:p=mult(p,x)
    return p


def even(weights,n):
    # A self-reversing activity polynomial of degree at most n, divided by
    # (1+x)^n, expressed in s=x/(1+x)^2=w/4.
    a=list(weights)+[0]*(n+1-len(weights))
    assert a==a[::-1]
    if n%2==0:assert a[n//2]%2==0
    return add(*(shift(powers(n-2*j,False),j,a[j] if 2*j<n else a[j]//2)
                  for j in range(n//2+1)))


def site(tree):
    units,arms=tree
    factors=[site(child) for d,child in arms]
    plus=product(add(shift(f,c=d),g)
                 for (d,child),(n,f,g) in zip(arms,factors))
    minus=shift(product(add(f,shift(g,c=d))
                       for (d,child),(n,f,g) in zip(arms,factors)),units)
    return units+sum(n for n,f,g in factors),plus,minus


def pad(tree):
    # Find a small multiplier (1 + 4*s)^k. A unit leaf with tanh^2 J=1/2
    # realizes 1+w up to a constant, without requiring that d be integral.
    n,f,g=site(tree)
    p=even(shift(mult(f,g),c=2),2*n)
    if min(p)>=0:return 0
    d=len(p)-1
    a=[v*4**(d-j) for j,v in enumerate(p)]
    def nonnegative(n):
        for k in range(n+1):
            falling=[1]
            reverse=[1]
            for j in range(d):
                falling.append(falling[-1]*(k-j))
                reverse.append(reverse[-1]*(n-k-j))
            if sum(v*falling[j]*reverse[d-j] for j,v in enumerate(a))<0:
                return False
        return True
    k=1
    while k<=65536 and not nonnegative(k+d):k*=2
    if k>65536:raise ArithmeticError("Long test: "+str(tree))
    return k


def test(sites,bonds):
    columns=[site(t) for t in sites]
    # The row is the spin at the leftmost site, the column the last spin.
    m=[[(columns[0][1]),()], [(),columns[0][2]]]
    for d,(n,p,q) in zip(bonds,columns[1:]):
        m=[[mult(add(shift(a,c=d),b),p),mult(add(a,shift(b,c=d)),q)]
            for a,b in m]
    n=sum(x for x,p,q in columns)
    den=even(add(*(v for r in m for v in r)),n)
    num=even(shift(mult(m[0][1],m[1][0]),c=2),2*n)
    assert min(ratio(num,mult(den,den),30))>=0
    return n


def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    rng=Random(53981)
    def leaf():return (rng.randrange(2),[])
    def spoke():
        return (rng.randrange(4),[(rng.randint(2,7),leaf())
                                 for _ in range(rng.randrange(4))])
    def branch():
        t=spoke()
        for j in range(rng.randrange(1,4)):
            t=(rng.randrange(3),[(rng.randint(2,7),t)])
        return t
    total=0
    demand=[]
    for r in range(90):
        spine=rng.randrange(2,9)
        sites=[spoke() for _ in range(spine)]
        assert all(pad(s)==0 for s in sites)
        sites[0]=branch()
        sites[-1]=branch()
        total+=test(sites,[rng.randint(2,9) for _ in range(spine-1)])
        demand.append(pad(branch()))
    example=(0,[(2,(1,[(3,(1,[]))]))])
    n,p,q=site(example)
    a=even(shift(mult(p,q),c=2),2*n)
    assert min(a)<0
    print("Decorated paths through degree 30:",90,"total field units:",total)
    print("Rooted trees tested for a multiplier:",len(demand),
          "needed one:",sum(x>0 for x in demand),"largest tested exponent:",max(demand))
    print("Two-edge example in s=w/4, scaled:",a,"exponent:",pad(example))
    print("PASS")
if __name__=="__main__":main()
