import itertools, sys
def sonuclar(sinir, a, b):
    s=set()
    if 1<=a+b<=sinir: s.add(a+b)
    if b<a and 1<=a-b<=sinir: s.add(a-b)
    if 1<=a*b<=sinir: s.add(a*b)
    if b>0 and a%b==0 and 1<=a//b<=sinir: s.add(a//b)
    return s
def en_az(sinir, baslangic, hedef, enfazla=8):
    ilk=frozenset(baslangic); h=set(hedef)
    if h<=ilk: return 0
    katman={ilk}; gorulen={ilk}
    for adim in range(1,enfazla+1):
        yeni=set()
        for d in katman:
            for a in d:
                for b in d:
                    for s in sonuclar(sinir,a,b):
                        if s not in d:
                            e=d|{s}
                            if e not in gorulen:
                                gorulen.add(e); yeni.add(e)
                                if h<=e: return adim
        katman=yeni
    return None
if __name__=="__main__":
    print(en_az(1000,[1],[29,15]), en_az(1000,[2,3],[266]))
