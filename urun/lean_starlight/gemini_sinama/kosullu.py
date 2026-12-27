import numpy as np, time, sys
import scipy.sparse as sp
from scipy.optimize import linprog
from aileler import kur
from dogruluk import en_az
def kosullu(sinir,bas,hed,T,aileler=(1,2,3,4,5,6,7,8),sec=None,tam=False):
    A,lo,hi,c,n,R,mi,ai=kur(sinir,bas,hed,T,list(aileler),ham=True)
    A=A.tocsc()
    erisim=[set(bas)]
    for t in range(1,T+1):
        yeni=set(erisim[-1])
        for (op,a,b,sn) in R:
            if a in erisim[-1] and b in erisim[-1]: yeni.add(sn)
        erisim.append(yeni)
    keep=np.zeros(n,bool)
    for m in range(1,sinir+1):
        for t in range(T+1):
            if m in erisim[t] or m in bas: keep[mi(m,t)]=True
    for r,(op,a,b,sn) in enumerate(R):
        for t in range(1,T+1):
            if a in erisim[t-1] and b in erisim[t-1]: keep[ai(r,t)]=True
    kolon=np.where(keep)[0]; pos={j:i for i,j in enumerate(kolon)}; nk=len(kolon)
    Ak=A[:,kolon].tocsr()
    bos=np.diff(Ak.indptr)==0
    Ak=Ak[~bos]; lok=lo[~bos]; hik=hi[~bos]
    kos=[(m,t) for t in range(1,T+1) for m in sorted(erisim[t]-set(bas))]
    tumkos=list(kos)
    if sec is not None: kos=[k for k in kos if k in sec]
    nc=len(kos)
    toplam=n+nc*nk
    ofs=lambda ci,j: n+ci*nk+pos[j]
    S=[];Sl=[];Su=[]
    def satir(kd,l,u): S.append(kd);Sl.append(l);Su.append(u)
    rows=[];cols=[];vals=[];lb=[];ub=[]
    def ekle(kd,l,u):
        r=len(lb)
        for j,v in kd.items(): rows.append(r);cols.append(j);vals.append(v)
        lb.append(l);ub.append(u)
    # temel blok
    Ac=A.tocoo()
    for i,j,v in zip(Ac.row,Ac.col,Ac.data):
        rows.append(i);cols.append(j);vals.append(v)
    lb+=list(lo);ub+=list(hi)
    for ci,(m,t) in enumerate(kos):
        yc={mi(m,t):1,mi(m,t-1):-1}
        # koşullu satırlar
        Ac2=Ak.tocoo()
        r0=len(lb)
        for i,j,v in zip(Ac2.row,Ac2.col,Ac2.data):
            rows.append(r0+i);cols.append(n+ci*nk+j);vals.append(v)
        for i in range(Ak.shape[0]):
            l,u=lok[i],hik[i]
            lb.append(-np.inf);ub.append(np.inf)
            if np.isfinite(u):
                pass
        # satır sınırları y ile: A X - u*y <= 0 ve A X - l*y >= 0 : iki ayrı satır gerekir
        # (satır r0+i üst sınır için; alt sınır ayrı satır)
        # bu yüzden satırları ayır:
        del lb[r0:];del ub[r0:]
        del rows[len(rows)-len(Ac2.row):];del cols[len(cols)-len(Ac2.row):];del vals[len(vals)-len(Ac2.row):]
        for i in range(Ak.shape[0]):
            ia,ib=Ak.indptr[i],Ak.indptr[i+1]
            gk={n+ci*nk+Ak.indices[q]:Ak.data[q] for q in range(ia,ib)}
            l,u=lok[i],hik[i]
            if np.isfinite(u):
                kd=dict(gk)
                for j,v in yc.items(): kd[j]=kd.get(j,0)-u*v
                ekle(kd,-np.inf,0)
            if np.isfinite(l):
                kd=dict(gk)
                for j,v in yc.items(): kd[j]=kd.get(j,0)-l*v
                ekle(kd,0,np.inf)
        for j in kolon:
            kd={n+ci*nk+pos[j]:1}
            for jj,v in yc.items(): kd[jj]=kd.get(jj,0)-v
            ekle(kd,-np.inf,0)
            ekle({n+ci*nk+pos[j]:1,j:-1},-np.inf,0)
        for mm in range(1,sinir+1):
            for tt in range(T+1):
                j=mi(mm,tt)
                if not keep[j]: continue
                if mm==m:
                    if tt<t: ekle({n+ci*nk+pos[j]:1},0,0)
                    else:
                        kd={n+ci*nk+pos[j]:1}
                        for jj,v in yc.items(): kd[jj]=kd.get(jj,0)-v
                        ekle(kd,0,0)
                elif tt==t and mm not in bas:
                    j0=mi(mm,t-1)
                    kd={n+ci*nk+pos[j]:1}
                    if keep[j0]: kd[n+ci*nk+pos[j0]]=-1
                    ekle(kd,0,0)
    kosid={k:i for i,k in enumerate(kos)}
    for r,(op,a,b,sn) in enumerate(R):
        if a!=b and a not in bas and b not in bas:
            for t in range(2,T+1):
                if not keep[ai(r,t)]: continue
                for (p,q) in ((a,b),(b,a)):
                    kd={ai(r,t):1}
                    for d in range(1,t):
                        if (p,d) in kosid and keep[mi(q,t-1)]:
                            ci=kosid[(p,d)]
                            kd[n+ci*nk+pos[mi(q,t-1)]]=kd.get(n+ci*nk+pos[mi(q,t-1)],0)-1
                    ekle(kd,-np.inf,0)
    M=sp.csr_matrix((vals,(rows,cols)),shape=(len(lb),toplam))
    lbv=np.array(lb);ubv=np.array(ub)
    ust=np.isfinite(ubv);alt=np.isfinite(lbv)
    Aub=sp.vstack([M[ust],-M[alt]]);bub=np.concatenate([ubv[ust],-lbv[alt]])
    cc=np.zeros(toplam);cc[:n]=c
    t0=time.time()
    res=linprog(cc,A_ub=Aub,b_ub=bub,bounds=(0,1),method="highs")
    if tam: return res.fun if res.status==0 else None,res.status,time.time()-t0,M.shape,nc
    return res.fun if res.status==0 else None,res.status,time.time()-t0,M.shape,nc,(None if res.status!=0 else res.x[:n]),tumkos,mi
if __name__=="__main__":
    ornek={"a":(30,[4],[11],4),"d":(30,[3],[19,24],5),"c":(30,[1,2],[5,17,26],6)}
    s=ornek[sys.argv[1]]
    g=en_az(s[0],s[1],s[2],8)
    v,st,sn,sek,nc=kosullu(*s)
    print(s[1],s[2],"gercek",g,"T",s[3],"kosullu",None if v is None else round(v,4),"durum",st,"sn",round(sn,1),"sekil",sek,"kosul",nc,flush=True)
