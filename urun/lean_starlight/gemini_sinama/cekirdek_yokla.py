import random, heapq, time, itertools
from gercek_bfs import sonuc, sinirsiz, gercek

def agac(sinir, taban):
    """agacMaliyet sabit nokta: taban sayıları bedava, her kullanımda yeniden üretim (paylaşım yok)."""
    INF = 10**9
    c = [INF]*(sinir+1)
    for v in taban: c[v] = 0
    h = [(0, v) for v in taban]; heapq.heapify(h); kes = set()
    while h:
        d, v = heapq.heappop(h)
        if v in kes: continue
        kes.add(v)
        for u in kes:
            for a, b in ((v, u), (u, v)):
                for i in range(4):
                    r = sonuc(sinir, i, a, b)
                    if r is None: continue
                    n = 1 + c[a] + c[b]
                    if n < c[r]:
                        c[r] = n; heapq.heappush(h, (n, r))
    return c

def cekirdekli(sinir, bas, hedef, kmax):
    """Paylaşılan düğümleri açıkça say: dizi = düğüm sıralaması, her düğümün bedeli = taban üstünde ağaç maliyeti.
       Oda sınırsız. Dönüş: {ekstra_düğüm_sayısı: en az toplam}"""
    hedef = tuple(sorted(set(hedef)))
    from functools import lru_cache
    @lru_cache(None)
    def c(S): return agac(sinir, tuple(sorted(S)))
    en = {}
    # Dijkstra: durum = (üretilmiş düğümler kümesi)
    ilk = frozenset(bas)
    dist = {ilk: 0}; h = [(0, 0, tuple(sorted(ilk)))]
    while h:
        d, _, t = heapq.heappop(h); S = frozenset(t)
        if dist.get(S) != d: continue
        if all(x in S for x in hedef):
            ek = len(S - ilk - set(hedef))
            if ek not in en or d < en[ek]: en[ek] = d
            continue
        if len(S - ilk - set(hedef)) > kmax: continue
        cs = c(S)
        for x in range(1, sinir+1):
            if x in S: continue
            y = cs[x]
            if y >= 10**9: continue
            T = S | {x}
            # hedef olmayan ekstra sayısı sınırı
            if len(T - ilk - set(hedef)) > kmax: continue
            if d + y < dist.get(T, 10**9):
                dist[T] = d + y; heapq.heappush(h, (d+y, len(T), tuple(sorted(T))))
    return en

if __name__ == "__main__":
    rng = random.Random(5); t0 = time.time()
    satir = []
    while len(satir) < 14 and time.time()-t0 < 600:
        sinir = 20
        bas = sorted(set(rng.randint(1, 4) for _ in range(rng.randint(1, 2))))
        hedef = sorted(set(rng.randint(6, sinir) for _ in range(rng.randint(2, 3))))
        gt = sinirsiz(sinir, bas, hedef)
        if gt is None or gt < 5: continue
        ag = agac(sinir, tuple(bas))
        agsum = sum(ag[x] for x in hedef)
        en = cekirdekli(sinir, bas, hedef, 4)
        kmin = min((k for k, v in en.items() if v == gt), default=None)
        satir.append((gt, agsum, kmin))
        print("sinir", sinir, bas, hedef, "gercek(oda sinirsiz)", gt, "agac_toplam", agsum, "en_az_ekstra_paylasilan", kmin, "k:maliyet", dict(sorted(en.items())), flush=True)
    print("n", len(satir), "agac==gercek:", sum(1 for g, a, k in satir if a == g), "agac>gercek:", sum(1 for g, a, k in satir if a > g))
