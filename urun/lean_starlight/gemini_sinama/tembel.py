import sys,time,json
from kosullu import *
from aileler import kur
from scipy.optimize import milp, LinearConstraint, Bounds
def tembel(sinir,bas,hed,T,tur=12):
    A,lo,hi,c,n,R,mi,ai=kur(sinir,bas,hed,T,[1,2,3,4,5,6,7,8],ham=True)
    r0=milp(c,constraints=LinearConstraint(A,lo,hi),bounds=Bounds(0,1))
    x=r0.x
    erisim=[set(bas)]
    for t in range(1,T+1):
        yeni=set(erisim[-1])
        for (op,a,b,sn) in R:
            if a in erisim[-1] and b in erisim[-1]: yeni.add(sn)
        erisim.append(yeni)
    kosa=[(m,t) for t in range(1,T+1) for m in sorted(erisim[t]-set(bas))]
    sec={k for k in kosa if x[mi(*k)]-x[mi(k[0],k[1]-1)]>1e-9}
    gecmis=[r0.fun]
    for i in range(tur):
        v,st,sn,sek,nc,x,tum,mi2=kosullu(sinir,bas,hed,T,sec=sec)
        gecmis.append(v)
        if v is None: return None,gecmis,sec
        yeni={k for k in tum if x[mi(*k)]-x[mi(k[0],k[1]-1)]>1e-9}-sec
        print("  tur",i,"deger",None if v is None else round(v,4),"kopya",nc,"sn",round(sn,1),"yeni",len(yeni),"sekil",sek,flush=True)
        if not yeni: return v,gecmis,sec
        sec|=yeni
    return v,gecmis,sec
if __name__=="__main__":
    sinir,bas,hed,g=json.loads(sys.argv[1])
    t0=time.time()
    v,gecmis,sec=tembel(sinir,bas,hed,g)
    print(json.dumps([None if v is None else v,round(time.time()-t0,1),len(sec)]))
