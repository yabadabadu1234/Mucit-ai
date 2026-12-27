import sys
from gercek_bfs import sonuc
def tek(sinir, hedef, ust=8):
    s0 = frozenset([1]); cur={s0}; gor={s0}
    if hedef==1: return 0
    for adim in range(1, ust+1):
        yeni=set()
        for S in cur:
            for a in S:
                for b in S:
                    for i in range(4):
                        r=sonuc(sinir,i,a,b)
                        if r is None or r in S: continue
                        if r==hedef: return adim
                        T=S|{r}
                        if T not in gor: gor.add(T); yeni.add(T)
        cur=yeni
    return None
for h in (11,13,83,89,71,113,193,131): print(h, tek(200,h))
