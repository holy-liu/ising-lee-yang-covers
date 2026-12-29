"""Exact polynomial check for the triangle response comparison."""
from collections import defaultdict
from math import comb
class Laurent(dict):
    @classmethod
    def E(cls,a):
        return cls({tuple(a):1})
    def __add__(p,q):
        r=Laurent(p)
        for a,n in q.items():r[a]=r.get(a,0)+n
        return Laurent((k,t) for k,t in r.items() if t)
    def __neg__(p):return Laurent((a,-n) for a,n in p.items())
    def __sub__(p,q):return p+(-q)
    def __rmul__(p,q):return Laurent((a,q*n) for a,n in p.items())
    def __mul__(p,q):
        r=defaultdict(int)
        for a,n in p.items():
            for b,m in q.items():
                r[tuple(u+v for u,v in zip(a,b))]+=n*m
        return Laurent((a,k) for a,k in r.items() if k)
    def __pow__(p,n):
        assert n==2
        return p*p

class Arg(tuple):
    def __add__(a,b):return Arg(u+v for u,v in zip(a,b))
    def __neg__(a):return Arg(-v for v in a)
    def __sub__(a,b):return a+(-b)
    def __rmul__(a,n):return Arg(u*n for u in a)
E=Laurent.E
def C(a):return E(a)+E(-a)
def S(a):return E(a)-E(-a)

def check(p):
    lo=[min(x) for x in zip(*p)]
    hi=[max(x) for x in zip(*p)]
    a=Laurent()
    for arg,v in p.items():
        r=tuple((x-y)//2 for x,y in zip(arg,lo))
        assert all(2*t==x-y for x,y,t in zip(arg,lo,r))
        a[r]=v
    for i in range(len(lo)):
        b=defaultdict(int)
        for arg,v in a.items():
            for t in range(arg[i]+1):
                b[arg[:i]+(t,)+arg[i+1:]]+=comb(arg[i],t)*v
        a=Laurent((arg,x) for arg,x in b.items() if x)
    return [(r,x) for r,x in a.items() if x<0],len(p),len(a),min(a.values()),max(a.values()),[int((x-y)/2) for x,y in zip(hi,lo)]

def difference(t_first):
    # Cone coordinates B,D,common interval, middle interval, final interval.
    B,D,l,m,n=[Arg(int(i==j) for i in range(5)) for j in range(5)]
    T=l+m+n
    t,d=(l,l+m) if t_first else (l+m,l)
    w,h=T-t,T-d
    u,v=B+t,D+d
    # C and S are twice the hyperbolic functions.
    den=C(u+v)*C(w+h)+C(u-v)*C(w-h)    # 4 times local bracket
    ref=E(T)*C(B+D)+E(-T)*C(B-D)       # 2 times base bracket
    num=S(2*v)*(C(2*w)+C(2*h))+S(2*u)*S(2*h)   # 4 times local numerator
    # 16 times the cross-multiplied difference in Equation (4).
    return num*ref**2-S(2*D)*den**2

def main():
    if not __debug__:
        raise RuntimeError("Do not disable assertions")
    for first in [True,False]:
        neg,terms,count,low,high,degrees=check(difference(first))
        print("t<=d" if first else "d<=t",
              "Laurent terms",terms,"shifted nonzero",count,
              "negative",len(neg),"range",low,high,"degrees",degrees)
        assert not neg and low>0 and count>0
    print("PASS")

if __name__=='__main__':
    main()

