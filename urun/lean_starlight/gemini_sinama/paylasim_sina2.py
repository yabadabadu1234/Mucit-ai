import random
from paylasim import *
random.seed(11)
for n,adet in ((16,25),(18,15)):
    tut=0
    for _ in range(adet):
        bas=random.sample(range(1,n+1),random.choice([1,2,3]))
        hed=random.sample(range(1,n+1),random.choice([1,2,4]))
        A=sabit(bas,n); g=bfs(bas,n,hed); p=en_kisa_paylasim(A,hed)
        if g==-1: continue
        if g==p: tut+=1
        else: print("FARK",n,bas,hed,g,p)
    print(n,"tutan",tut,"/",adet,flush=True)
