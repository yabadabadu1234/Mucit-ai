import sys, itertools, random
from collections import deque

def sonuc(sinir, i, a, b):
    if i == 0:
        r = a + b
        return r if 1 <= r <= sinir else None
    if i == 1:
        r = a - b
        return r if b < a and 1 <= r <= sinir else None
    if i == 2:
        r = a * b
        return r if 1 <= r <= sinir else None
    if b > 0 and a % b == 0:
        r = a // b
        return r if 1 <= r <= sinir else None
    return None

def sinirsiz(sinir, bas, hedef):
    h = set(hedef)
    ilk = frozenset(bas)
    if h <= ilk:
        return 0
    k = deque([(ilk, 0)])
    gor = {ilk}
    while k:
        d, n = k.popleft()
        for a in d:
            for b in d:
                for i in range(4):
                    r = sonuc(sinir, i, a, b)
                    if r is None or r in d:
                        continue
                    y = d | {r}
                    if y in gor:
                        continue
                    if h <= y:
                        return n + 1
                    gor.add(y)
                    k.append((y, n + 1))
    return None

def gercek(sinir, oda, bas, hedef, ust=40):
    h = tuple(sorted(set(hedef)))
    hi = {v: j for j, v in enumerate(h)}
    tam = (1 << len(h)) - 1
    def maske(m, v):
        return m | (1 << hi[v]) if v in hi else m
    m0 = 0
    for v in bas:
        m0 = maske(m0, v)
    oda0 = tuple(sorted(list(bas) + [0] * (oda - len(bas))))
    if m0 == tam:
        return 0
    k = deque([((oda0, m0), 0)])
    gor = {(oda0, m0)}
    while k:
        (d, m), n = k.popleft()
        if n >= ust:
            continue
        dolu = [v for v in d if v]
        for a in set(dolu):
            for b in set(dolu):
                for i in range(4):
                    r = sonuc(sinir, i, a, b)
                    if r is None:
                        continue
                    m2 = maske(m, r)
                    for w in set(d):
                        l = list(d)
                        l.remove(w)
                        l.append(r)
                        nd = tuple(sorted(l))
                        if m2 == tam:
                            return n + 1
                        s = (nd, m2)
                        if s in gor:
                            continue
                        gor.add(s)
                        k.append((s, n + 1))
    return None

if __name__ == "__main__":
    rng = random.Random(7)
    sinir = int(sys.argv[1]); oda = int(sys.argv[2]); deneme = int(sys.argv[3])
    ayri = 0; toplam = 0; farklar = []
    for _ in range(deneme):
        adet = rng.randint(1, oda)
        bas = [rng.randint(1, sinir) for _ in range(adet)]
        hedef = [rng.randint(1, sinir) for _ in range(rng.randint(1, 2))]
        u = sinirsiz(sinir, bas, hedef)
        g = gercek(sinir, oda, bas, hedef)
        toplam += 1
        if u != g:
            ayri += 1
            farklar.append((bas, hedef, u, g))
    print("sinir", sinir, "oda", oda, "deneme", toplam, "ayrilan", ayri)
    for f in farklar[:15]:
        print(f)
