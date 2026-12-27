import numpy as np, sys, itertools
def yeni(S,n):
    r=set()
    L=sorted(S)
    for a in L:
        for b in L:
            for v in (a+b,a*b):
                if 1<=v<=n and v not in S: r.add(v)
            if a>b and (a-b) not in S: r.add(a-b)
            if b>0 and a%b==0 and a//b not in S: r.add(a//b)
    return r
def katman(bas,n,T):
    k=[{frozenset(bas)}]
    for t in range(T):
        s=set()
        for S in k[-1]:
            for v in yeni(S,n): s.add(S|{v})
        k.append(s)
    return k
def bag(K,n):
    out=[]
    for c in range(1,n):
        sat={}
        for S in K:
            l=sum(1<<(x-1) for x in S if x<=c); r=sum(1<<(x-c-1) for x in S if x>c)
            sat.setdefault(l,[]).append(r)
        ls=sorted(sat); rs=sorted({r for v in sat.values() for r in v})
        ri={r:i for i,r in enumerate(rs)}
        M=np.zeros((len(ls),len(rs)))
        for i,l in enumerate(ls):
            for r in sat[l]: M[i,ri[r]]=1
        out.append(np.linalg.matrix_rank(M))
    return out
if __name__=="__main__":
  n=int(sys.argv[1]); T=int(sys.argv[2])
  ks=katman([1],n,T)
  print([len(x) for x in ks])
  pass
