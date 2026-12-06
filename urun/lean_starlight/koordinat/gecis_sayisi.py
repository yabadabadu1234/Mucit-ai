import random, sys
from collections import Counter
sys.path.insert(0, '..')
sys.path.insert(0, '../gemini_sinama')
from gercek_bfs import sonuc

AIL = {0: 0, 1: 0, 2: 1, 3: 1}

def katmanli(sinir, bas, hedef, izinli=(0, 1, 2, 3)):
    h = tuple(sorted(set(hedef))); hi = {v: j for j, v in enumerate(h)}; tam = (1 << len(h)) - 1
    def mk(m, v): return m | (1 << hi[v]) if v in hi else m
    m0 = 0
    for v in bas: m0 = mk(m0, v)
    s0 = frozenset(bas)
    if m0 == tam: return 0, 0
    cur = {(s0, m0, -1): 0}
    gor = set(cur)
    for adim in range(1, 13):
        yeni = {}
        for (S, m, son), sw in cur.items():
            for a in S:
                for b in S:
                    for i in izinli:
                        r = sonuc(sinir, i, a, b)
                        if r is None or r in S: continue
                        f = AIL[i]
                        c = sw + (1 if son != -1 and son != f else 0)
                        key = (S | {r}, mk(m, r), f)
                        if key not in yeni or yeni[key] > c: yeni[key] = c
        bitis = [c for (S, m, f), c in yeni.items() if m == tam]
        if bitis: return adim, min(bitis)
        cur = yeni
    return None, None

if __name__ == "__main__":
    rng = random.Random(5)
    sinir = 40; T = int(sys.argv[1])
    dag = Counter(); tek = Counter(); satir = []
    for _ in range(T):
        bas = [rng.randint(1, 4) for _ in range(rng.randint(1, 2))]
        hedef = [rng.randint(5, sinir) for _ in range(rng.randint(1, 3))]
        k, sw = katmanli(sinir, bas, hedef)
        if k is None: continue
        dag[sw] += 1
        ka, _ = katmanli(sinir, bas, hedef, (0, 1))
        km, _ = katmanli(sinir, bas, hedef, (2, 3))
        tek[(ka == k) or (km == k)] += 1
        satir.append((bas, hedef, k, sw, ka, km))
    print("örnek", sum(dag.values()))
    print("en kısa programlar içinde asgarî geçiş sayısı dağılımı (geçiş = toplamsal ile çarpımsal aile arası değişim):", sorted(dag.items()))
    print("tek ailenin (yalnız +,− yahut yalnız ×,÷) mutlak asgarîyi verdiği örnek:", tek[True], "vermediği:", tek[False])
    for s in satir[:8]: print(s)
