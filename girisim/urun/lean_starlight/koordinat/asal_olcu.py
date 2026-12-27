import sys, time
N = 200
def bits(m):
    while m:
        l = m & -m
        yield l.bit_length() - 1
        m ^= l
def sonuclar(S, v):
    # S: bit maskesi küme (bit i = i sayısı canlı), yeni değerler maskesi
    L = list(bits(S)); yeni = 0
    for a in L:
        for b in L:
            for r in (a + b, a - b if a > b else 0, a * b, a // b if b and a % b == 0 else 0):
                if 1 <= r <= N and not (S >> r) & 1:
                    yeni |= 1 << r
    return yeni
t0 = time.time()
ilk = 1 << 1
cur = {ilk}; gor = {ilk}
maliyet = {1: 0}
for adim in range(1, 8):
    yeni_katman = set()
    for S in cur:
        y = sonuclar(S, None)
        for r in bits(y):
            if r not in maliyet: maliyet[r] = adim
            T = S | (1 << r)
            if T not in gor:
                gor.add(T); yeni_katman.add(T)
    print("adim", adim, "durum", len(yeni_katman), "bulunan", len(maliyet), "sn", round(time.time() - t0), flush=True)
    cur = yeni_katman
    if len(maliyet) == N or time.time() - t0 > 480 or len(cur) > 4_000_000: break
import json
json.dump(maliyet, open("maliyet200.json", "w"))
