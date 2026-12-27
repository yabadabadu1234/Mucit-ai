import numpy as np, time, sys, json
import scipy.sparse as sp
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from aileler import kur
from dogruluk import en_az

class Sistem:
    def __init__(self,sinir,bas,hed,T):
        self.sinir,self.bas,self.hed,self.T=sinir,bas,hed,T
        A,lo,hi,c,n,R,mi,ai=kur(sinir,bas,hed,T,[1,2,3,4,5,6,7,8],ham=True)
        self.A,self.lo,self.hi,self.c,self.n,self.R,self.mi,self.ai=A.tocsr(),lo,hi,c,n,R,mi,ai
        erisim=[set(bas)]
        for t in range(1,T+1):
            yeni=set(erisim[-1])
            for (op,a,b,sn) in R:
                if a in erisim[-1] and b in erisim[-1]: yeni.add(sn)
            erisim.append(yeni)
        self.erisim=erisim
        keep=np.zeros(n,bool)
        for m in range(1,sinir+1):
            for t in range(T+1):
                if m in erisim[t] or m in bas: keep[mi(m,t)]=True
        for r,(op,a,b,sn) in enumerate(R):
            for t in range(1,T+1):
                if a in erisim[t-1] and b in erisim[t-1]: keep[ai(r,t)]=True
        self.keep=keep
        self.kolon=np.where(keep)[0]; self.pos={j:i for i,j in enumerate(self.kolon)}; self.nk=len(self.kolon)
        Ak=A.tocsc()[:,self.kolon].tocsr()
        bos=np.diff(Ak.indptr)==0
        self.Ak=Ak[~bos]; self.lok=lo[~bos]; self.hik=hi[~bos]
        self.tumkos=[(m,t) for t in range(1,T+1) for m in sorted(erisim[t]-set(bas))]
        self.tumset=set(self.tumkos)
    def coz(self,sec1,sec2):
        n,nk,pos,mi,ai,T,R,bas=self.n,self.nk,self.pos,self.mi,self.ai,self.T,self.R,self.bas
        keep=self.keep
        satirlar=[]  # (dict,lo,hi)
        blk={}
        sayac=[n]
        def kol(key,j):
            return j if key is None else blk[key]+pos[j]
        def ac(key):
            blk[key]=sayac[0]; sayac[0]+=nk
        def ekle(kd,l,u): satirlar.append((kd,l,u))
        # temel
        Ac=self.A.tocoo()
        temel={}
        for i,j,v in zip(Ac.row,Ac.col,Ac.data): temel.setdefault(i,{})[j]=v
        for i in range(self.A.shape[0]): satirlar.append((temel[i],self.lo[i],self.hi[i]))
        def blok(key,conds,agirlik,ebeveynler):
            ac(key)
            Ak=self.Ak
            for i in range(Ak.shape[0]):
                ia,ib=Ak.indptr[i],Ak.indptr[i+1]
                gk={blk[key]+Ak.indices[q]:Ak.data[q] for q in range(ia,ib)}
                l,u=self.lok[i],self.hik[i]
                if np.isfinite(u):
                    kd=dict(gk)
                    for j,v in agirlik.items(): kd[j]=kd.get(j,0)-u*v
                    ekle(kd,-np.inf,0)
                if np.isfinite(l):
                    kd=dict(gk)
                    for j,v in agirlik.items(): kd[j]=kd.get(j,0)-l*v
                    ekle(kd,0,np.inf)
            for j in self.kolon:
                kd={kol(key,j):1}
                for jj,v in agirlik.items(): kd[jj]=kd.get(jj,0)-v
                ekle(kd,-np.inf,0)
                for pk in ebeveynler:
                    ekle({kol(key,j):1,kol(pk,j):-1},-np.inf,0)
            for (m,t) in conds:
                for mm in range(1,self.sinir+1):
                    for tt in range(T+1):
                        j=mi(mm,tt)
                        if not keep[j]: continue
                        if mm==m:
                            if tt<t: ekle({kol(key,j):1},0,0)
                            else:
                                kd={kol(key,j):1}
                                for jj,v in agirlik.items(): kd[jj]=kd.get(jj,0)-v
                                ekle(kd,0,0)
                        elif tt==t and mm not in bas:
                            j0=mi(mm,t-1)
                            kd={kol(key,j):1}
                            if keep[j0]: kd[kol(key,j0)]=-1
                            ekle(kd,0,0)
        for k in sorted(sec1):
            m,t=k
            blok(('1',k),[k],{mi(m,t):1,mi(m,t-1):-1},[])
        def anahtar(k1,k2):
            a,b=sorted([k1,k2],key=lambda z:(z[1],z[0]))
            return ('2',a,b),a,b
        sec2k=set()
        for (k1,k2) in sec2:
            key,a,b=anahtar(k1,k2)
            if key in sec2k: continue
            sec2k.add(key)
            m2,t2=b
            ag={}
            for j,v in ((mi(m2,t2),1),(mi(m2,t2-1),-1)):
                if keep[j]: ag[kol(('1',a),j)]=v
            ebv=[('1',a)]+([('1',b)] if ('1',b) in blk else [])
            blok(key,[a,b],ag,ebv)
        # çift-girdi bağları
        for r,(op,a,b,sn) in enumerate(R):
            if a!=b and a not in bas and b not in bas:
                for t in range(2,T+1):
                    if not keep[ai(r,t)]: continue
                    for (p,q) in ((a,b),(b,a)):
                        if not keep[mi(q,t-1)]: continue
                        kd={ai(r,t):1}
                        for d in range(1,t):
                            if ('1',(p,d)) in blk:
                                cc=kol(('1',(p,d)),mi(q,t-1)); kd[cc]=kd.get(cc,0)-1
                        ekle(kd,-np.inf,0)
                        # ikinci mertebe: birinci mertebe blok içinde
                        for k1 in sec1:
                            if ('1',k1) not in blk: continue
                            if not keep[ai(r,t)]: continue
                            kd2={kol(('1',k1),ai(r,t)):1}
                            tam=True
                            for d in range(1,t):
                                if (p,d)==k1:
                                    cc=kol(('1',k1),mi(q,t-1)); kd2[cc]=kd2.get(cc,0)-1
                                elif d==k1[1] or (p,d) not in self.tumset:
                                    continue
                                else:
                                    key,_,_=anahtar(k1,(p,d))
                                    if key in blk:
                                        cc=kol(key,mi(q,t-1)); kd2[cc]=kd2.get(cc,0)-1
                                    else: tam=False
                            if tam: ekle(kd2,-np.inf,0)
        rows=[];cols=[];vals=[];lb=[];ub=[]
        for i,(kd,l,u) in enumerate(satirlar):
            for j,v in kd.items(): rows.append(i);cols.append(j);vals.append(v)
            lb.append(l);ub.append(u)
        toplam=sayac[0]
        M=sp.csr_matrix((vals,(rows,cols)),shape=(len(lb),toplam))
        lbv=np.array(lb);ubv=np.array(ub)
        us=np.isfinite(ubv);al=np.isfinite(lbv)
        Aub=sp.vstack([M[us],-M[al]]);bub=np.concatenate([ubv[us],-lbv[al]])
        cc=np.zeros(toplam);cc[:n]=self.c
        t0=time.time()
        res=linprog(cc,A_ub=Aub,b_ub=bub,bounds=(0,1),method="highs")
        return res,time.time()-t0,M.shape,blk

def coz_tembel(sinir,bas,hed,T,mertebe=2,tur=14):
    S=Sistem(sinir,bas,hed,T)
    r0=milp(S.c,constraints=LinearConstraint(S.A,S.lo,S.hi),bounds=Bounds(0,1))
    x=r0.x; mi=S.mi
    dog=lambda xx,k: xx[mi(*k)]-xx[mi(k[0],k[1]-1)]
    sec1={k for k in S.tumkos if dog(x,k)>1e-9}
    sec2=set()
    for i in range(tur):
        res,sn,sek,blk=S.coz(sec1,sec2)
        if res.status!=0: return None,res.status,sec1,sec2
        x=res.x
        yeni1={k for k in S.tumkos if dog(x,k)>1e-9}-sec1
        yeni2=set()
        if mertebe>=2:
            for k1 in sec1:
                key=('1',k1)
                if key not in blk: continue
                for k2 in S.tumkos:
                    if k2[1]<=k1[1]: continue
                    j=mi(*k2); j0=mi(k2[0],k2[1]-1)
                    w=(x[blk[key]+S.pos[j]] if S.keep[j] else 0)-(x[blk[key]+S.pos[j0]] if S.keep[j0] else 0)
                    if w>1e-6 and (k1,k2) not in sec2: yeni2.add((k1,k2))
        if mertebe>=2:
            for k1 in sec1:
                key=('1',k1)
                if key not in blk: continue
                for r,(op,a,b,sn) in enumerate(S.R):
                    if a==b or a in bas or b in bas: continue
                    for t in range(2,T+1):
                        j=S.ai(r,t)
                        if not S.keep[j] or x[blk[key]+S.pos[j]]<=1e-6: continue
                        for p in (a,b):
                            for d in range(1,t):
                                if (p,d)!=k1 and d!=k1[1] and (p,d) in S.tumset:
                                    pr=(k1,(p,d)) if k1[1]<d else ((p,d),k1)
                                    if pr not in sec2: yeni2.add(pr)
        print("  tur",i,"deger",round(res.fun,4),"k1",len(sec1),"k2",len(sec2),"yeni",len(yeni1),len(yeni2),"sn",round(sn,1),"sekil",sek,flush=True)
        for (k1,k2) in yeni2:
            for kk in (k1,k2):
                if kk not in sec1: yeni1.add(kk)
        if not yeni1 and not yeni2: return res.fun,0,sec1,sec2
        sec1|=yeni1; sec2|=yeni2
    return res.fun,1,sec1,sec2
if __name__=="__main__":
    sinir,bas,hed,g=json.loads(sys.argv[1]); mert=int(sys.argv[2]) if len(sys.argv)>2 else 2
    t0=time.time()
    v,st,s1,s2=coz_tembel(sinir,bas,hed,g,mert)
    print(json.dumps([v,st,round(time.time()-t0,1),len(s1),len(s2)]))
