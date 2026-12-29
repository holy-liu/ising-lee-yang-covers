from orbits import *
def split(P,drop,a):
    # delete a vertex "drop", then test if the cover splits at a.
    # normalize on spanning tree with root off both vertices
    rows=[i for i in range(3) if i!=drop]
    cols=[i for i in range(4) if i+3!=drop]
    if rows[0]==a: rows=rows[1:]+rows[:1]
    if cols[0]+3==a: cols=cols[1:]+cols[:1]
    if rows[0]==a or cols[0]+3==a: return False
    ports={0}
    for i in rows:
        for j in cols:
            k=mul[inv[P[rows[0]][j]]][mul[P[i][j]][mul[inv[P[i][cols[0]]]][P[rows[0]][cols[0]]]]]
            if i==a or j+3==a: ports.add(k)
            elif k: return False
    return len(ports)<=2
def possible(P):
    return [(v,a) for v in range(7) for a in range(7) if v!=a and split(P,v,a)]
if __name__=='__main__':
    cases=catalog()
    print(Counter((g,min(d),bool(possible(array(k)))) for k,g,n,d in cases))
    print([(label(k),possible(array(k))[:2]) for k,g,n,d in cases if min(d)==3 and possible(array(k))])

