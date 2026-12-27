import sys
sys.path.insert(0, '../gemini_sinama')
from gercek_bfs import sonuc
AIL = {0: 0, 1: 0, 2: 1, 3: 1}
def katman(sinir, oda, bas, hedef, ust=12):
    h = tuple(sorted(set(hedef))); hi = {v: j for j, v in enumerate(h)}; tam = (1 << len(h)) - 1
    mk = lambda m, v: m | (1 << hi[v]) if v in hi else m
    m0 = 0
    for v in bas: m0 = mk(m0, v)
    s0 = frozenset(bas)
    if m0 == tam: return 0, 0
    cur = {(s0, m0, -1): 0}
    for adim in range(1, ust + 1):
        yeni = {}
        for (S, m, son), sw in cur.items():
            for a in S:
                for b in S:
                    for i in range(4):
                        r = sonuc(sinir, i, a, b)
                        if r is None: continue
                        f = AIL[i]; c = sw + (1 if son != -1 and son != f else 0)
                        if r in S: ys = [S]
                        elif len(S) < oda: ys = [S | {r}]
                        else: ys = [(S - {w}) | {r} for w in S]
                        for nd in ys:
                            key = (nd, mk(m, r), f)
                            if key not in yeni or yeni[key] > c: yeni[key] = c
        bit = [c for (S, m, f), c in yeni.items() if m == tam]
        if bit: return adim, min(bit)
        cur = yeni
    return None, None
if __name__ == "__main__":
    for bas, hed, sn, oda in (([3],[11,28],30,2), ([1],[27,29,6],30,2), ([1],[15,23],24,48), ([1],[15,29],30,48), ([1],[23],24,48), ([1],[15,23],30,48)):
        print(bas, hed, "sinir", sn, "oda", oda, "->", katman(sn, oda, bas, hed))
