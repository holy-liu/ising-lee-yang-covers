"""Exact orbits of three-sheeted covers of K_{3,4}.
P[i][j] maps row-i sheet labels to column-j sheet labels.
"""
from itertools import product,permutations
from collections import Counter
from math import factorial
import csv

S=list(permutations(range(3)))
mul=tuple(tuple(S.index(tuple(a[j] for j in b)) for b in S) for a in S)
inv=tuple(row.index(0) for row in mul)
conj=tuple(tuple(mul[mul[u][v]][inv[u]] for v in range(6)) for u in range(6))
def array(k):
    return ((0,0,0,0),(0,)+k[:3],(0,)+k[3:])

def normalize(P,rows,cols):
    r,c=rows[0],cols[0]
    right=[mul[inv[P[i][c]]][P[r][c]] for i in rows[1:]]
    return tuple(mul[inv[P[r][j]]][mul[P[i][j]][u]] for i,u in zip(rows[1:],right) for j in cols[1:])

def orbit(P):
    return {tuple(con[p] for p in h)
            for rows in permutations(range(3)) for cols in permutations(range(4))
            for h in [normalize(P,rows,cols)] for con in conj}

def largest(k):
    if not any(k):
        return 1
    return 2 if any(all(S[u][i]==i for u in k) for i in range(3)) else 3

def degen(P):
    rows,cols=list(range(3)),list(range(4))
    return tuple(largest(normalize(P,[i for i in rows if i!=a],[j for j in cols if 3+j!=a])) for a in range(7))

def catalog():
    seen=set()
    records=[]
    for k in product(range(6),repeat=6):
        if k in seen: continue
        P=array(k)
        o=orbit(P)
        assert k==min(o) and not o & seen
        seen.update(o)
        if largest(k)<3: continue
        g="C3" if set(k)<={0,3,4} else "S3"
        deletion=degen(P)
        records.append((k,g,len(o),deletion))
    assert len(seen)==6**6 and len(records)==112
    return records

def label(k):
    return 'p'+''.join(map(str,k))

if __name__=='__main__':
    R=catalog()
    with open('orbits.csv','w',newline='',encoding='utf-8') as out:
        w=csv.writer(out)
        w.writerow(['key','monodromy','orbit','min','drop_q0','drop_q1','drop_q2','drop_a','drop_b','drop_c','drop_d'])
        for k,g,n,a in R:
            w.writerow([label(k),g,n,min(a),*a])
    print('normalized assignments',6**6,'connected',sum(n for k,g,n,a in R))
    print('classes by group and best deletion',sorted(Counter((g,min(a)) for _,g,_,a in R).items()))
    print('deletion row only vs column only',sorted(Counter((min(a[:3]),min(a[3:])) for _,_,_,a in R).items()))
    print('first new examples',[(label(k),a) for k,_,_,a in R if min(a)==2][:4])

