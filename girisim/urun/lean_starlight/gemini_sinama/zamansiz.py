import itertools, numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
from dogruluk import en_az
from milp_dene import tepkimeler

def zamansiz(sinir,bas,hed,tur=80):
    R=tepkimeler(sinir); nR=len(R)
    nb=[m for m in range(1,sinir+1) if m not in bas]
    vi={m:i for i,m in enumerate(nb)}
    n=len(nb)+nR
    uret={};ciftler={}
    for i,(op,a,b,s) in enumerate(R):
        if s in vi: uret.setdefault(s,[]).append(i)
        for g in {a,b}:
            if g in vi: ciftler.setdefault((g,s),[]).append(i)
    A=[];B=[];Ae=[];Be=[]
    def satir(k): 
        v=np.zeros(n)
        for j,c in k.items(): v[j]+=c
        return v
    for m in nb:
        k={vi[m]:1}
        for r in uret.get(m,[]): k[len(nb)+r]=-1
        Ae.append(satir(k));Be.append(0)
    for m in hed:
        if m in vi: Ae.append(satir({vi[m]:1}));Be.append(1)
    for (g,s),liste in ciftler.items():
        k={len(nb)+r:1 for r in liste}; k[vi[g]]=-1
        A.append(satir(k));B.append(0)
    for r,(op,a,b,s) in enumerate(R):
        if s in bas: Ae.append(satir({len(nb)+r:1}));Be.append(0)
    c=np.zeros(n); c[:len(nb)]=1
    kesim=0
    for _ in range(tur):
        res=linprog(c,A_ub=np.array(A) if A else None,b_ub=B if B else None,A_eq=np.array(Ae),b_eq=Be,bounds=(0,1),method="highs")
        if res.status!=0: return None,kesim,res
        x=res.x
        destek=[m for m in nb if x[vi[m]]>1e-9]
        akt=[(r,x[len(nb)+r]) for r in range(nR) if x[len(nb)+r]>1e-9]
        yeni=[]
        def giris(K):
            return sum(v for r,v in akt if R[r][3] in K and R[r][1] not in K and R[r][2] not in K)
        for h in destek:
            if x[vi[h]]<1e-6: continue
            diger=[m for m in destek if m!=h]
            eniyi=None
            if len(diger)<=14:
                for ks in range(len(diger)+1):
                    for alt in itertools.combinations(diger,ks):
                        K=set(alt)|{h}; g=giris(K)
                        if eniyi is None or g<eniyi[0]: eniyi=(g,K)
            else:
                K={h}; g=giris(K)
                gelisti=True
                while gelisti:
                    gelisti=False
                    for m in diger:
                        K2=K^{m}
                        if h not in K2: continue
                        g2=giris(K2)
                        if g2<g-1e-12: K,g,gelisti=K2,g2,True
                eniyi=(g,K)
            if eniyi[0]<x[vi[h]]-1e-7: yeni.append((h,eniyi[1]))
        if not yeni: return res.fun,kesim,res
        for h,K in yeni:
            k={}
            for r,(op,a,b,s) in enumerate(R):
                if s in K and a not in K and b not in K: k[len(nb)+r]=-1
            k[vi[h]]=1
            A.append(satir(k));B.append(0);kesim+=1
    return res.fun,kesim,res
if __name__=="__main__":
    for sinir,bas,hed in [(30,[1,2],[5,17,26]),(30,[3],[19,24]),(40,[2,1],[13]),(30,[4],[11]),(60,[2,3],[56])]:
        g=en_az(sinir,bas,hed,8)
        d,k,_=zamansiz(sinir,bas,hed)
        print(sinir,bas,hed,"gercek",g,"deger",None if d is None else round(d,4),"kesim",k,flush=True)
