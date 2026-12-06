import json, collections
c = {int(k): v for k, v in json.load(open("maliyet200.json")).items()}
N = 200
def asalmi(n): return n > 1 and all(n % q for q in range(2, int(n ** .5) + 1))
def carpanlar(n):
    f = []; d = 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f
print("maliyet düzeyi: toplam | asal | bileşik | asal oranı")
for k in range(0, 8):
    L = [n for n in c if c[n] == k]
    a = sum(asalmi(n) for n in L)
    print(k, len(L), a, len(L) - a, round(a / len(L), 2) if L else None)
print()
for lo, hi in ((2, 50), (51, 100), (101, 150), (151, 200)):
    P = [c[n] for n in range(lo, hi + 1) if asalmi(n)]; B = [c[n] for n in range(lo, hi + 1) if not asalmi(n)]
    print("band", lo, hi, "asal ort", round(sum(P) / len(P), 2), "n", len(P), "| bileşik ort", round(sum(B) / len(B), 2), "n", len(B))
print()
# asal çarpan sayısı Omega ile maliyet
for om in range(1, 8):
    L = [c[n] for n in range(2, N + 1) if len(carpanlar(n)) == om]
    if L: print("Omega", om, "adet", len(L), "ort", round(sum(L) / len(L), 2), "min", min(L), "maks", max(L))
print()
# komşu bileşiklik: p-1 veya p+1 maliyeti
sapma = collections.Counter()
for p in range(3, N):
    if asalmi(p):
        sapma[c[p] - min(c[p - 1], c[p + 1] if p + 1 <= N else 99)] += 1
print("asal p için c(p) − min(c(p−1), c(p+1)) dağılımı:", sorted(sapma.items()))
sapma = collections.Counter()
for n in range(4, N):
    if not asalmi(n):
        sapma[c[n] - min(c[n - 1], c[n + 1] if n + 1 <= N else 99)] += 1
print("bileşik n için aynı fark dağılımı:", sorted(sapma.items()))
print()
print("en pahalı (7) sayılar:", [n for n in c if c[n] == 7])
print("maliyet-6 asallar:", [n for n in c if c[n] == 6 and asalmi(n)])
