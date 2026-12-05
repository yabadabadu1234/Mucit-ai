import sys, time, random, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
from dogruluk import en_az, sonuclar

def tepkimeler(sinir):
    liste=[]
    for a in range(1,sinir+1):
        for b in range(1,sinir+1):
            if a+b<=sinir and a<=b: liste.append(('+',a,b,a+b))
            if b<a: liste.append(('-',a,b,a-b))
            if a*b<=sinir and a<=b: liste.append(('*',a,b,a*b))
            if a%b==0 and a//b>=1: liste.append(('/',a,b,a//b))
    return [r for r in liste if r[3]!=r[1] and r[3]!=r[2]]

def coz(sinir, baslangic, hedef, tavan):
    R=tepkimeler(sinir); nR=len(R); nM=sinir+1
    def mi(m,t): return (m-1)*(tavan+1)+t
    def ai(r,t): return nM*0+ (sinir)*(tavan+1) + r*tavan + (t-1)
    n=sinir*(tavan+1)+nR*tavan
    satir=[]; alt=[]; ust=[]
    def ekle(katsayilar, a, u):
        satir.append(katsayilar); alt.append(a); ust.append(u)
    uretenler={}; kullananlar={}
    for i,(op,a,b,s) in enumerate(R):
        uretenler.setdefault(s,[]).append(i)
        kullananlar.setdefault(a,[]).append(i)
        if b!=a: kullananlar.setdefault(b,[]).append(i)
    for m in range(1,sinir+1):
        ekle({mi(m,0):1}, 1 if m in baslangic else 0, 1 if m in baslangic else 0)
        for t in range(1,tavan+1):
            if m in baslangic:
                ekle({mi(m,t):1},1,1)
            else:
                k={mi(m,t):1, mi(m,t-1):-1}
                for r in uretenler.get(m,[]): k[ai(r,t)]=k.get(ai(r,t),0)-1
                ekle(k,0,0)
    for m in hedef: ekle({mi(m,tavan):1},1,1)
    for t in range(1,tavan+1):
        ekle({ai(r,t):1 for r in range(nR)},0,1)
        for m in range(1,sinir+1):
            k={ai(r,t):1 for r in kullananlar.get(m,[])}
            if k:
                k[mi(m,t-1)]=-1
                ekle(k,-np.inf,0)
    A=lil_matrix((len(satir),n))
    for i,k in enumerate(satir):
        for j,v in k.items(): A[i,j]=v
    c=np.zeros(n)
    for r in range(nR):
        for t in range(1,tavan+1): c[ai(r,t)]=1
    t0=time.time()
    sonuc=milp(c,constraints=LinearConstraint(A.tocsr(),alt,ust),integrality=np.ones(n),bounds=Bounds(0,1))
    gecen=time.time()-t0
    if sonuc.status==0: return round(sonuc.fun), gecen
    return None, gecen

if __name__=="__main__":
    sinir=int(sys.argv[1]); tavan=int(sys.argv[2]); adet=int(sys.argv[3])
    random.seed(7)
    yanlis=0; toplam=0; sure=0
    for _ in range(adet):
        bas=random.sample(range(1,min(sinir,8)+1),random.choice([1,2]))
        hed=random.sample(range(2,sinir+1),random.choice([1,2]))
        gercek=en_az(sinir,bas,hed,tavan)
        sonuc,g=coz(sinir,bas,hed,tavan)
        sure+=g; toplam+=1
        if gercek!=sonuc:
            yanlis+=1; print("FARK",bas,hed,gercek,sonuc)
        print(bas,hed,gercek,sonuc,round(g,2),flush=True)
    print("toplam",toplam,"yanlis",yanlis,"sure",round(sure,1))
