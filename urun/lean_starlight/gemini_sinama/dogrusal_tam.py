import sys, numpy as np, scipy.sparse as sp
from scipy.optimize import milp, LinearConstraint, Bounds
def dortluler(sinir):
    q=[]
    for a in range(1,sinir+1):
        for b in range(1,sinir+1):
            if a+b<=sinir: q.append((0,a,b,a+b))
            if b<a: q.append((1,a,b,a-b))
            if a*b<=sinir: q.append((2,a,b,a*b))
            if a%b==0: q.append((3,a,b,a//b))
    return q
def kur(sinir,oda,T,baslangic,hedef,gevsek):
    Q=dortluler(sinir); nq=len(Q); V=sinir
    idx={}; n=[0]
    def yeni(ad,*k):
        idx[(ad,)+k]=n[0]; n[0]+=1
    for t in range(1,T+1):
        yeni('e',t)
        for q in range(nq): yeni('q',t,q)
        for r in range(oda):
            yeni('rb',t,r); yeni('ri',t,r); yeni('ry',t,r)
            for v in range(1,V+1):
                for ad in ('s','ob','oi','y','k'): yeni(ad,t,r,v)
    satir=[];kol=[];deg=[];alt=[];ust=[]
    sat=[0]
    def esit(terimler,sag_lo,sag_hi):
        for k,c in terimler: satir.append(sat[0]); kol.append(k); deg.append(c)
        alt.append(sag_lo); ust.append(sag_hi); sat[0]+=1
    def durum(t,r,v):
        return idx[('s',t,r,v)] if t>0 else None
    sabit0={ (r,v) for r,v in baslangic }
    for t in range(1,T+1):
        e=idx[('e',t)]
        if t>1: esit([(e,1),(idx[('e',t-1)],-1)],-np.inf,0)
        esit([(idx[('q',t,q)],1) for q in range(nq)]+[(e,-1)],0,0)
        for ad in ('rb','ri','ry'):
            esit([(idx[(ad,t,r)],1) for r in range(oda)]+[(e,-1)],0,0)
        for v in range(1,V+1):
            for tip,ad in ((1,'ob'),(2,'oi')):
                esit([(idx[(ad,t,r,v)],1) for r in range(oda)]+[(idx[('q',t,q)],-1) for q in range(nq) if Q[q][tip]==v],0,0)
            sonuc_t=[(idx[('q',t,q)],1) for q in range(nq) if Q[q][3]==v]
            esit([(idx[('y',t,r,v)],1) for r in range(oda)]+[(k,-c) for k,c in sonuc_t],0,0)
        for r in range(oda):
            esit([(idx[('s',t,r,v)],1) for v in range(1,V+1)],0,1)
            for v in range(1,V+1):
                onceki=(1 if (r,v) in sabit0 else 0) if t==1 else None
                for ad,rs in (('ob','rb'),('oi','ri')):
                    o=idx[(ad,t,r,v)]; rr=idx[(rs,t,r)]
                    if t==1:
                        esit([(o,1),(rr,-onceki)],0,0) if onceki else esit([(o,1)],0,0)
                    else:
                        p=idx[('s',t-1,r,v)]
                        esit([(o,1),(rr,-1)],-np.inf,0); esit([(o,1),(p,-1)],-np.inf,0); esit([(o,1),(rr,-1),(p,-1)],-1,np.inf)
                ry=idx[('ry',t,r)]; y=idx[('y',t,r,v)]; kk=idx[('k',t,r,v)]
                esit([(y,1),(ry,-1)],-np.inf,0)
                if t==1:
                    esit([(kk,1)],onceki,onceki) if False else None
                    if onceki: esit([(kk,1),(ry,1)],1,1)
                    else: esit([(kk,1)],0,0)
                else:
                    p=idx[('s',t-1,r,v)]
                    esit([(kk,1),(p,-1)],-np.inf,0); esit([(kk,1),(ry,1)],-np.inf,1); esit([(kk,1),(p,-1),(ry,1)],0,np.inf)
                esit([(idx[('s',t,r,v)],1),(y,-1),(kk,-1)],0,0)
    for h in hedef:
        if any(v==h for _,v in baslangic): continue
        esit([(idx[('s',t,r,h)],1) for t in range(1,T+1) for r in range(oda)],1,np.inf)
    A=sp.csr_matrix((deg,(satir,kol)),shape=(sat[0],n[0]))
    c=np.zeros(n[0])
    for t in range(1,T+1): c[idx[('e',t)]]=1
    integ=np.zeros(n[0]) if gevsek else np.ones(n[0])
    r=milp(c,constraints=LinearConstraint(A,alt,ust),integrality=integ,bounds=Bounds(0,1),options={'time_limit':600})
    return n[0],sat[0],r.status,(r.fun if r.x is not None else None)
if __name__=="__main__":
    sinir,oda,T=map(int,sys.argv[1:4]); bas=[(i,int(x)) for i,x in enumerate(sys.argv[4].split(","))]; hed=[int(x) for x in sys.argv[5].split(',')]
    for g in (True,False): print("gevsek" if g else "tam",kur(sinir,oda,T,bas,hed,g),flush=True)
