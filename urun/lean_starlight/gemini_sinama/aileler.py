import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from dogruluk import en_az
from milp_dene import tepkimeler

def tavan_deger(bas, t):
    enb=max(bas)
    if enb==1: return 1 if t==0 else 2**(2**(t-1))
    return enb**(2**t)

def kur(sinir, bas, hed, T, aileler, tamsayi=False, ham=False):
    R=tepkimeler(sinir); nR=len(R)
    mi=lambda m,t:(m-1)*(T+1)+t
    ai=lambda r,t: sinir*(T+1)+r*T+(t-1)
    n=sinir*(T+1)+nR*T
    S=[];lo=[];hi=[]
    def ekle(k,a,u): S.append(k);lo.append(a);hi.append(u)
    uret={};kul={}
    for i,(op,a,b,s) in enumerate(R):
        uret.setdefault(s,[]).append(i); kul.setdefault(a,[]).append(i)
        if b!=a: kul.setdefault(b,[]).append(i)
    for m in range(1,sinir+1):
        ekle({mi(m,0):1},int(m in bas),int(m in bas))
        for t in range(1,T+1):
            if m in bas: ekle({mi(m,t):1},1,1)
            else:
                k={mi(m,t):1,mi(m,t-1):-1}
                for r in uret.get(m,[]): k[ai(r,t)]=k.get(ai(r,t),0)-1
                ekle(k,0,0)
    for m in hed: ekle({mi(m,T):1},1,1)
    for t in range(1,T+1):
        ekle({ai(r,t):1 for r in range(nR)},0,1)
        for m in range(1,sinir+1):
            k={ai(r,t):1 for r in kul.get(m,[])}
            if k: k[mi(m,t-1)]=-1; ekle(k,-np.inf,0)
    ciftler={}
    for i,(op,a,b,s) in enumerate(R):
        for g in {a,b}: ciftler.setdefault((g,s),[]).append(i)
    if 1 in aileler:
        for t in range(T+1):
            td=tavan_deger(bas,t)
            for m in range(td+1,sinir+1): ekle({mi(m,t):1},0,0)
    if 2 in aileler:
        for t in range(2,T+1):
            k={ai(r,t):1 for r in range(nR)}
            for r in range(nR): k[ai(r,t-1)]=k.get(ai(r,t-1),0)-1
            ekle(k,-np.inf,0)
        enerken=next(t for t in range(T+2) if tavan_deger(bas,t)>=max(hed)) if True else 0
        zorunlu=max(enerken,len(set(hed)-set(bas)))
        for t in range(1,min(zorunlu,T)+1):
            ekle({ai(r,t):1 for r in range(nR)},1,1)
    if 3 in aileler:
        for esik in range(max(bas),max(hed)):
            k={}
            for i,(op,a,b,s) in enumerate(R):
                if a<=esik and b<=esik and s>esik:
                    for t in range(1,T+1): k[ai(i,t)]=1
            ekle(k,1,np.inf)
    if 4 in aileler:
        for (g,s),liste in ciftler.items():
            if g in bas: continue
            for z in range(1,T+1):
                k={}
                for r in liste:
                    for t in range(1,z+1): k[ai(r,t)]=1
                k[mi(g,z-1)]=-1
                ekle(k,-np.inf,0)
    if 5 in aileler:
        for g in set(hed)-set(bas):
            for t in range(1,T+1):
                k={ai(r,t):1 for r in range(nR)}
                k[mi(g,t-1)]=1
                ekle(k,1,np.inf)
    if 6 in aileler:
        cift={}
        for i,(op,a,b,sn) in enumerate(R):
            if a!=b and a not in bas and b not in bas:
                cift.setdefault((min(a,b),max(a,b)),[]).append(i)
        for (p,q),liste in cift.items():
            for r in liste: ekle({ai(r,2):1},0,0) if T>=2 else None
            for t in range(3,T+1):
                for z in range(1,t):
                    k={}
                    for r in liste: k[ai(r,t)]=k.get(ai(r,t),0)+1
                    for m in (p,q):
                        k[mi(m,t-1)]=k.get(mi(m,t-1),0)-1
                        k[mi(m,z)]=k.get(mi(m,z),0)+1
                        k[mi(m,z-1)]=k.get(mi(m,z-1),0)-1
                    ekle(k,-np.inf,0)
    if 7 in aileler:
        from math import gcd
        from functools import reduce
        ob=reduce(gcd,bas)
        asallar=[p for p in range(2,ob+1) if ob%p==0 and all(p%d for d in range(2,p))]
        for p in asallar:
            for m in range(1,sinir+1):
                if m%p==0: continue
                for z in range(1,T+1):
                    k={mi(m,z):1}
                    for i,(op,a,b,sn) in enumerate(R):
                        if op=='/' and a%p==0 and b%p==0 and sn%p!=0:
                            for t in range(1,z+1): k[ai(i,t)]=k.get(ai(i,t),0)-1
                    ekle(k,-np.inf,0)
    if 8 in aileler and T>=3:
        ilk=set(sn for (op,a,b,sn) in R if a in bas and b in bas)
        for m in range(1,sinir+1):
            if m not in bas and m not in ilk: ekle({mi(m,1):1},0,0)
        cift8={}
        for i,(op,a,b,sn) in enumerate(R):
            if a!=b and a not in bas and b not in bas:
                cift8.setdefault((min(a,b),max(a,b)),[]).append(i)
        def uyumlu(hedefm,izin):
            ok=set(bas)|{izin}
            return [i for i in uret.get(hedefm,[]) if R[i][1] in ok and R[i][2] in ok]
        for (p,q),liste in cift8.items():
            for (x1,x2) in ((p,q),(q,p)):
                k={ai(r,3):1 for r in liste}
                for u in uyumlu(x2,x1): k[ai(u,2)]=k.get(ai(u,2),0)-1
                k[mi(x2,1)]=k.get(mi(x2,1),0)-1
                ekle(k,-np.inf,0)
    A=lil_matrix((len(S),n))
    for i,k in enumerate(S):
        for j,v in k.items(): A[i,j]=v
    c=np.zeros(n)
    for r in range(nR):
        for t in range(1,T+1): c[ai(r,t)]=1
    if ham: return A.tocsr(),np.array(lo,float),np.array(hi,float),c,n,R,mi,ai
    sonuc=milp(c,constraints=LinearConstraint(A.tocsr(),lo,hi),integrality=np.ones(n) if tamsayi else np.zeros(n),bounds=Bounds(0,1))
    return sonuc, R, mi, ai
if __name__=="__main__":
    ornekler=[(40,[1],[29,15]),(60,[2,3],[56]),(40,[1],[37]),(40,[1],[37,31])]
    for sinir,bas,hed in ornekler:
        g=en_az(sinir,bas,hed,10)
        for T in (g,g+2):
            satir=[]
            for aile in ([],[1],[2],[3],[4],[1,2,3,4]):
                s,_,_,_=kur(sinir,bas,hed,T,aile)
                satir.append("yok" if s.status!=0 else round(s.fun,3))
            print(sinir,bas,hed,"gercek",g,"T",T,"| ailelersiz,1,2,3,4,hepsi:",satir,flush=True)
