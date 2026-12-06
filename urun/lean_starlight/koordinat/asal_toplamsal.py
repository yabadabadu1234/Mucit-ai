import json, time
N = 200
c = {int(k): v for k, v in json.load(open("maliyet200.json")).items()}
def bits(m):
    while m:
        l = m & -m; yield l.bit_length() - 1; m ^= l
def asalmi(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
ca = {1: 0}; cur = {1 << 1}; gor = set(cur); t0 = time.time()
for adim in range(1, 12):
    yeni = set()
    for S in cur:
        L = list(bits(S))
        for a in L:
            for b in L:
                for r in (a + b, a - b if a > b else 0):
                    if 1 <= r <= N and not (S >> r) & 1:
                        if r not in ca: ca[r] = adim
                        T = S | (1 << r)
                        if T not in gor: gor.add(T); yeni.add(T)
    cur = yeni
    if len(ca) == N or time.time() - t0 > 240 or len(cur) > 3_000_000: break
print("toplamsal bulunan", len(ca), "son adım", adim)
fark = {}
for p in range(2, N + 1):
    if asalmi(p) and p in ca: fark.setdefault(c[p] - ca[p], []).append(p)
print("asallar için dört işlem maliyeti − yalnız toplama-çıkarma maliyeti:", {k: len(v) for k, v in sorted(fark.items())})
fb = {}
for n in range(2, N + 1):
    if not asalmi(n) and n in ca: fb.setdefault(c[n] - ca[n], []).append(n)
print("bileşikler için aynı fark:", {k: len(v) for k, v in sorted(fb.items())})
print("çarpımsal haritadan en çok kazanan asallar (fark<=-2):", [p for k, v in fark.items() if k <= -2 for p in v][:20])
