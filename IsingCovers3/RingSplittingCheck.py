"""Independent finite checks for RingSplitting.md. Standard library only.
Edges carry exp(2J). Transfer polynomials initially use exp(-2h).
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from functools import lru_cache
from FourPortsCheck import poly,transfer,cut
from HighFieldCheck import add,mult,shift,minus
from ReconnectionCheck import ratio
from TwistDescentCheck import walsh


def mm(P,Q):
    return [add(*(mult(P[i+2*k],Q[k+2*j]) for k in (0,1)))
            for j in (0,1) for i in (0,1)]


def trace(P):return add(P[0],P[3])
def sub(P):return minus(P[0],P[3])


def checks(T,m,orders):
    I=[(1,),(),(),(1,)]
    A=[I]
    for i in range(max(map(sum,orders))):
        A.append(mm(A[-1],T))
    a=mult(T[0],T[3])
    b=mult(T[1],T[2])
    det=minus(a,b)
    K=add(a,shift(b,c=3))
    L=trace(T)
    t2,t3=map(trace,A[2:4])
    # The cleared three-ring identity in the numerator polynomials.
    assert shift(mult(mult(mult(L,L),K),t2),c=2)==minus(
        shift(mult(mult(L,t2),t3),c=2),
        mult(sub(A[2]),add(mult(sub(T),t3),mult(sub(A[3]),L))))
    assert min(ratio(poly(mult(K,L),3*m,False),poly(t3,3*m,False)))>=0
    core=[(0,2,7),(1,2,5),(1,3,3),(0,3,2),(2,3,5)]
    fields=[1,0,2,1]
    count=0
    for p,q in orders:
        n=p+q
        N=sum(fields)+n*m
        # Direct sums for a split ring, the two-contact ring, a split
        # with one contact, and the corresponding one-contact ring.
        z=[[() for _ in range(5)] for k in range(4)]
        B=trace(A[q])
        for s in range(16):
            i=s&1
            j=(s>>1)&1
            w=cut(s,core)
            h=sum(f for r,f in enumerate(fields) if (s>>r)&1)
            V=[mult(A[p][3*i],A[q][3*j]),mult(A[p][i+2*j],A[q][j+2*i]),
               mult(A[p][3*i],B),A[n][3*i]]
            D=(1,)
            for _ in range(min(p,q)):D=mult(D,det)
            expected=mult(D,A[abs(q-p)][3*(j if q>=p else i)]) if i!=j else ()
            assert minus(V[0],V[1])==expected
            assert minus(V[2],V[3])==mult(D,A[abs(q-p)][3*(1-i if q>=p else i)])
            for k,P in enumerate(V):
                t=shift(P,h,w)
                for r in range(5):
                    z[k][r]=add(z[k][r],shift(t,c=(-1)**((s>>r)&1)))
        for x,y in ((0,1),(2,3)):
            P,Q=poly(z[x][4],N,False),poly(z[y][4],N,False)
            assert min(ratio(P,Q))>=0
            for r in range(4):
                u=ratio(poly(z[x][r],N,True),P)
                v=ratio(poly(z[y][r],N,True),Q)
                assert all(a<=b for a,b in zip(u,v))
                count+=1
    return count


def angular(ports,base,interior,links,root_count):
    # One distinct field colour at each exterior vertex. Internal vertices
    # in corresponding locations receive the same variable. A link can run
    # to a free joint, omitted from the field colours.
    n=max(max(a,b) for a,b in ports)+1
    m=len(ports)
    N=n+interior*m
    groups=[[r] for r in range(root_count)]
    groups.extend([n+k*interior+i for k in range(m)] for i in range(interior))
    E=list(base)
    for k,(a,b) in enumerate(ports):
        S=[a,b]+[n+k*interior+i for i in range(interior)]
        E.extend((S[i],S[j],d) for i,j,d in links)
    H=walsh([cut(s,E) for s in range(1<<N)])

    @lru_cache(None)
    def u(b,word):
        if not word:return H[b]
        return sum(u(b^(1<<r),word[1:]) for r in groups[word[0]])

    @lru_cache(None)
    def value(x,L):
        v=F((-1)**(len(L)//2)*u(1<<x,L),H[0])
        for a in range(1,1<<len(L)):
            if a.bit_count()%2:continue
            P=tuple(c for k,c in enumerate(L) if (a>>k)&1)
            Q=tuple(c for k,c in enumerate(L) if not (a>>k)&1)
            v-=F((-1)**(len(P)//2)*u(0,P),H[0])*value(x,Q)
        return v
    results=[value(x,L) for k in (1,3,5)
             for L in combinations_with_replacement(range(len(groups)),k)
             for x in range(root_count)]
    u.cache_clear()
    value.cache_clear()
    return results


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    pairs=[(p,q) for p in range(1,7) for q in range(1,7)]+[(1,12),(12,1),(7,9)]
    networks=[
        (0,[(0,1,3)],[]),
        (1,[(0,2,2),(2,1,5)],[1]),
        (2,[(0,2,4),(1,2,3),(2,3,7),(1,3,8)],[1,1]),
        (3,[(0,2,2),(2,1,6),(2,4,4),(1,3,2),(0,3,3),(3,4,5)],[1,0,1])]
    k=sum(checks(transfer(n,E,f),sum(f),pairs) for n,E,f in networks)
    print("Ordered pairs of lengths:",len(pairs),"networks:",len(networks))
    print("One- and two-contact high-field comparisons:",k,"through degree 18")
    print("Mixed angular derivatives through degree 5")
    O=[(0,1,3),(0,2,4),(2,1,7),(0,3,4),(1,4,5),(3,4,2)]
    # Three additional free joints, one loop of length two and one of length three.
    cases=[("2+3",[(0,5),(5,0),(1,6),(6,7),(7,1)],
            [(0,5),(5,1),(1,6),(6,7),(7,0)]),
           ("1+1+1+1+1",[(i,i) for i in range(5)],
            [(i,(i+1)%5) for i in range(5)])]
    for name,P,Q in cases:
        U,V=[angular(S,O,1,networks[1][1],5) for S in (P,Q)]
        assert all(x<=y for x,y in zip(U,V))
        print(name,len(U),"strict",sum(x<y for x,y in zip(U,V)))
    print("PASS")


if __name__=="__main__":main()
