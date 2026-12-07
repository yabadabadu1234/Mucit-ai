import time
from collections import deque
from gercek_bfs import sonuc

def tek_hedef_maliyetleri(sinir, bas, ust, tavan):
    """başlangıçtan ≤ust adımda elde edilebilen her sayı için en az adım (oda sınırsız, tek hedef)."""
    ilk = frozenset(bas); en = {v: 0 for v in bas}
    k = deque([(ilk, 0)]); gor = {ilk}
    while k:
        d, n = k.popleft()
        if n >= ust: continue
        for a in d:
            for b in d:
                for i in range(4):
                    r = sonuc(sinir, i, a, b)
                    if r is None or r in d: continue
                    y = d | {r}
                    if y in gor: continue
                    gor.add(y)
                    if r not in en: en[r] = n + 1
                    if len(gor) > tavan: return en, False
                    k.append((y, n + 1))
    return en, True

t = time.time()
en, tam = tek_hedef_maliyetleri(200, [1], 5, 6_000_000)
print("sinir 200, {1}: 5 adimda ulasilan sayi:", len(en), "tam tarama:", tam, "sure %.0f" % (time.time()-t))
for n in (81, 131, 143, 189, 191, 192, 193, 194):
    print("c(%d) = %s" % (n, en.get(n, ">5")))
from collections import Counter
print("adim -> kac sayi:", sorted(Counter(en.values()).items()))
