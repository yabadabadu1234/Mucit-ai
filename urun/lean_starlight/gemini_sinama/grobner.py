import sys, time, json, sympy as sp
from sympy import symbols, groebner, Poly
from dogruluk import en_az
def kur(bas,hed,sure,oda,sinir):
    V={}
    def v(ad): 
        if ad not in V: V[ad]=sp.Symbol(ad)
        return V[ad]
    P=[]
    durum=lambda a,o: (sp.Integer(bas[o]) if o<len(bas) else sp.Integer(0)) if a==0 else v(f"d{a}_{o}")
    for a in range(1,sure+1):
        sb=[v(f"sb{a}_{o}") for o in range(oda)]; si=[v(f"si{a}_{o}") for o in range(oda)]; sy=[v(f"sy{a}_{o}") for o in range(oda)]
        for lst in (sb,si,sy):
            for z in lst: P.append(z*(z-1))
            P.append(sum(lst)-1)
        b1,b2,sn=v(f"b{a}"),v(f"i{a}"),v(f"s{a}")
        P.append(b1-sum(sb[o]*durum(a-1,o) for o in range(oda)))
        P.append(b2-sum(si[o]*durum(a-1,o) for o in range(oda)))
        for z in (b1,b2,sn):
            P.append(sp.prod([z-k for k in range(1,sinir+1)]))
        ops=[v(f"t{a}"),v(f"c{a}"),v(f"p{a}"),v(f"l{a}")]
        for z in ops: P.append(z*(z-1))
        P.append(sum(ops)-1)
        P.append(ops[0]*(sn-b1-b2)+ops[1]*(sn+b2-b1)+ops[2]*(sn-b1*b2)+ops[3]*(sn*b2-b1))
        for o in range(oda):
            P.append(durum(a,o)-sy[o]*sn-(1-sy[o])*durum(a-1,o))
    for h in set(hed)-set(bas):
        P.append(sp.prod([v(f"s{a}")-h for a in range(1,sure+1)]))
    return P,list(V.values())
if __name__=="__main__":
    bas,hed,sure,oda,sinir=json.loads(sys.argv[1])
    P,vs=kur(bas,hed,sure,oda,sinir)
    t0=time.time()
    G=groebner(P,*vs,order='grevlex')
    print("baz",bas,"hedef",hed,"sure",sure,"oda",oda,"sinir",sinir,"degisken",len(vs),"denklem",len(P),"bir_ideal_mi",list(G.exprs)==[1],"taban_eleman",len(G.exprs),"sn",round(time.time()-t0,1),"gercek_en_az",en_az(sinir,bas,hed,8))
