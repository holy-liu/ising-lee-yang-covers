"""Direct test of the transfer identity, independent of spin-enumeration tests."""
from itertools import product
from math import prod

def check(T,n):
    def d(i):return T[i][i]
    def c(i):return T[0][i]+T[1][i]
    def r(i):return sum(T[i])
    def path(a):return prod(T[i][j] for i,j in zip(a,a[1:]))
    def loops(a):return prod(d(i) for i in a)
    def gap(a):return loops(a)-path(a)*T[a[-1]][a[0]]
    delta=d(0)*d(1)-T[0][1]*T[1][0]
    z=sum(map(sum,T))
    for i,j in product(range(2),repeat=2):
        assert z*d(i)-c(i)*r(i)==delta
        assert r(i)*d(j)-T[i][j]*r(j)==(i!=j)*delta
        assert d(i)*c(j)-c(i)*T[i][j]==(i!=j)*delta
        assert c(i)*r(j)-z*T[j][i]==(1 if i!=j else -1)*delta
    def block(a):
        terms=sum((a[j-1]!=a[j])*c(a[0])*path(a[:j])*loops(a[j+1:]) for j in range(1,len(a)))
        return terms+(a[0]!=a[-1])*c(a[1])*path(a[1:])
    for s in product(range(2),repeat=n):
        assert z*gap(s)==delta*(gap(s[1:])+block(s))
        assert z**(n-1)*gap(s)==sum(delta**j*z**(n-1-j)*block(s[j-1:]) for j in range(1,n))
    return 2**n

def main():
    if not __debug__:raise RuntimeError("Assertions required")
    m=[((3,1),(2,5)),((13,9),(4,12)),((3,3),(3,3)),((3,9),(8,1)),((2,1),(1,2))]
    total=sum(check(T,n) for n in range(2,11) for T in m)
    print("transfer strings",total,"matrices",len(m),"lengths 2-10")
    print("PASS")
if __name__=="__main__":main()

