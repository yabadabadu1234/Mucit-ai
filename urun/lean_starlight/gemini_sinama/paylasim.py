import sys, itertools, random, time
sys.setrecursionlimit(10000)
def minimaller(fam):
    fam=sorted(set(fam),key=len); out=[]
    for s in fam:
        if not any(o<=s for o in out): out.append(s)
    return out
def carp(a,b):
    return minimaller([x|y for x in a for y in b])
def sabit(bas,n):
    A={i:[] for i in range(1,n+1)}
    for b in bas: A[b]=[frozenset()]
    degisti=True
    while degisti:
        degisti=False
        for s in range(1,n+1):
            if s in bas: continue
            yeni=list(A[s])
            for p in range(1,n+1):
                for q in range(1,n+1):
                    ok=(p+q==s) or (p-q==s and q<p) or (p*q==s) or (s*q==p)
                    if ok and A[p] and A[q]:
                        yeni+= [x|{s} for x in carp(A[p],A[q])]
            m=minimaller(yeni)
            if set(m)!=set(A[s]): A[s]=m; degisti=True
    return A
def en_kisa_paylasim(A,hed):
    fam=[frozenset()]
    for h in hed:
        if not A[h]: return None
        fam=carp(fam,A[h])
    return min(len(s) for s in fam)
from mps_olc import yeni as yeni_adim
def bfs(bas,n,hed):
    k={frozenset(bas)}; t=0
    while True:
        if any(set(hed)<=S for S in k): return t
        s=set()
        for S in k:
            for v in yeni_adim(S,n): s.add(S|{v})
        if not s: return None
        k=s; t+=1
        if t>12: return -1
