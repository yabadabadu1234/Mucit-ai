import random, sys
from collections import deque
from gercek_bfs import gercek, sonuc

def kume(sinir, oda, bas, hedef):
    h = tuple(sorted(set(hedef))); hi = {v:j for j,v in enumerate(h)}; tam=(1<<len(h))-1
    def mk(m,v): return m|(1<<hi[v]) if v in hi else m
    m0=0
    for v in bas: m0=mk(m0,v)
    s0=frozenset(bas)
    if len(s0)>oda: return None
    if m0==tam: return 0
    k=deque([((s0,m0),0)]); g={(s0,m0)}; say=1
    while k:
        (d,m),n=k.popleft()
        for a in d:
            for b in d:
                for i in range(4):
                    r=sonuc(sinir,i,a,b)
                    if r is None: continue
                    m2=mk(m,r)
                    if m2==tam: return n+1,say
                    ysy=[d|{r}] if (len(d)<oda and r not in d) else []
                    if r in d: ysy=[d]
                    elif len(d)>=oda: ysy=[(d-{w})|{r} for w in d]
                    for nd in ysy:
                        s=(nd,m2)
                        if s in g: continue
                        g.add(s); say+=1; k.append((s,n+1))
    return None

rng=random.Random(int(sys.argv[3]))
sinir=int(sys.argv[1]); oda=int(sys.argv[2]); ayri=0; T=int(sys.argv[4])
for _ in range(T):
    bas=[rng.randint(1,4) for _ in range(rng.randint(1,min(oda,2)))]
    hedef=[rng.randint(5,sinir) for _ in range(rng.randint(2,3))]
    g=gercek(sinir,oda,bas,hedef,ust=14)
    a=kume(sinir,oda,bas,hedef)
    a=a[0] if isinstance(a,tuple) else a
    if a!=g: ayri+=1; print(bas,hedef,g,a)
print("kume modeli ile gercek arasinda ayrilan",ayri,"/",T)
