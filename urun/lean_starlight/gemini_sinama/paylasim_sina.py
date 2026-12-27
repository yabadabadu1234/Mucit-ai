import random, time
from paylasim import *
random.seed(7)
for n in (10,12,14):
    t0=time.time(); tut=yanlis=0; bos=0; maxaile=0
    for _ in range(40):
        bas=random.sample(range(1,n+1),random.choice([1,1,2]))
        hed=random.sample(range(1,n+1),random.choice([1,2,3]))
        A=sabit(bas,n)
        maxaile=max(maxaile,max(len(v) for v in A.values()))
        g=bfs(bas,n,hed); p=en_kisa_paylasim(A,hed)
        if g==-1: continue
        if g==p: tut+=1
        else:
            yanlis+=1; print("FARK",n,bas,hed,"bfs",g,"aile",p)
    print(n,"tutan",tut,"farkli",yanlis,"en büyük aile",maxaile,"sn",round(time.time()-t0,1))
