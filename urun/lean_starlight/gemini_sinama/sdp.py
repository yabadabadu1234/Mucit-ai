import numpy as np, cvxpy as cp, sys, time
from aileler import kur
from dogruluk import en_az
from milp_dene import tepkimeler
def sdp(sinir,bas,hed,T,aileler=(1,2,3,4,5,6,7,8)):
    A,lo,hi,c,n,R,mi,ai=kur(sinir,bas,hed,T,list(aileler),ham=True)
    x=cp.Variable(n)
    kis=[x>=0,x<=1]
    A=A.tocsr()
    fu=np.isfinite(hi); fl=np.isfinite(lo)
    kis+=[A[fu]@x<=hi[fu], A[fl]@x>=lo[fl]]
    erisim=[set(bas)]
    for t in range(1,T+1):
        yeni=set(erisim[-1])
        for (op,a,b,sn) in R:
            if a in erisim[-1] and b in erisim[-1]: yeni.add(sn)
        erisim.append(yeni)
    idx={}
    for t in range(1,T+1):
        for m in sorted(erisim[t]-set(bas)):
            idx[(m,t)]=len(idx)+1
    dim=len(idx)+1; d=dim-1
    ks=list(idx.items())
    maddeler=np.array([k[0][0] for k in ks]); zamanlar=np.array([k[0][1] for k in ks])
    Y=cp.Variable((dim,dim),PSD=True)
    kis.append(Y[0,0]==1)
    dogum=cp.hstack([x[mi(m,t)]-x[mi(m,t-1)] for (m,t),i in ks])
    v=Y[0,1:]
    kis+=[v==dogum, cp.diag(Y[1:,1:])==v]
    Z=Y[1:,1:]
    maske=((maddeler[:,None]==maddeler[None,:])|(zamanlar[:,None]==zamanlar[None,:]))&~np.eye(d,dtype=bool)
    kis+=[Z>=0, cp.multiply(maske.astype(float),Z)==0]
    um=np.ones((d,1))
    kis+=[Z<=um@cp.reshape(v,(1,d),order="C"), Z<=cp.reshape(v,(d,1),order="C")@um.T, Z>=um@cp.reshape(v,(1,d),order="C")+cp.reshape(v,(d,1),order="C")@um.T-1]
    for r,(op,a,b,sn) in enumerate(R):
        if a!=b and a not in bas and b not in bas:
            for t in range(2,T+1):
                terim=[Y[idx[(a,z1)],idx[(b,z2)]] for z1 in range(1,t) for z2 in range(1,t) if z1!=z2 and (a,z1) in idx and (b,z2) in idx]
                kis.append(x[ai(r,t)]<=(sum(terim) if terim else 0))
    p=cp.Problem(cp.Minimize(c@x),kis)
    t0=time.time(); p.solve(solver=cp.CLARABEL)
    return p.value,p.status,time.time()-t0,dim
if __name__=="__main__":
    for sinir,bas,hed,T in [(40,[2,1],[13],4),(30,[4],[11],4),(30,[1,2],[5,17,26],6),(30,[3],[19,24],5)]:
        g=en_az(sinir,bas,hed,8)
        v,st,sn,dim=sdp(sinir,bas,hed,T)
        print(bas,hed,"gercek",g,"T",T,"sdp",None if v is None else round(v,4),st,"sn",round(sn,1),"boyut",dim,flush=True)
