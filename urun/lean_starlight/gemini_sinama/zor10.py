import random, time, json
from gercek_bfs import gercek
rng = random.Random(7)
adaylar = []
t0 = time.time()
while time.time() - t0 < 420 and len(adaylar) < 400:
    sinir = rng.choice((30, 40, 50))
    oda = rng.choice((2, 3, 4))
    bas = sorted(set(rng.randint(1, 5) for _ in range(rng.randint(1, 3))))
    hedef = sorted(set(rng.randint(7, sinir) for _ in range(rng.randint(2, 3))))
    r = gercek(sinir, oda, bas, hedef, ust=11)
    if r is not None:
        adaylar.append((r, sinir, oda, bas, hedef))
adaylar.sort(reverse=True)
sec = []
for a in adaylar:
    if all(a[1:] != b[1:] for b in sec):
        sec.append(a)
    if len(sec) == 10: break
for a in sec: print(a)
json.dump(sec, open('zor10.json', 'w'))
print(len(adaylar))
