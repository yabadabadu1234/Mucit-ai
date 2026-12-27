import time
from paylasim import *
for n in (16,20,24,30):
    t0=time.time(); A=sabit([1],n)
    print(n,"en büyük aile",max(len(v) for v in A.values()),"toplam küme",sum(len(v) for v in A.values()),"en büyük küme boyu",max(len(s) for v in A.values() for s in v),"sn",round(time.time()-t0,1),flush=True)
