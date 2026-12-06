import random
from kosullu import *
random.seed(11)
say=0;bv=0
for _ in range(60):
    sinir=random.choice([30,40])
    bas=random.sample(range(1,6),random.choice([1,2]))
    hed=random.sample(range(2,sinir+1),random.choice([1,2,3]))
    g=en_az(sinir,bas,hed,7)
    if g is None or g==0: continue
    v,st,sn,sek,nc=kosullu(sinir,bas,hed,g)
    say+=1
    bos=None if v is None else g-v
    if v is None or bos>1e-6: bv+=1
    print(sinir,bas,hed,"gercek",g,"kosullu",None if v is None else round(v,4),"sn",round(sn,1),"BOSLUK" if (v is None or bos>1e-6) else "",flush=True)
print("toplam",say,"boslukVar",bv)
