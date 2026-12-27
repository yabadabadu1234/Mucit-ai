import random, time, json
from gercek_bfs import gercek
rng = random.Random(11)
ad = []
t0 = time.time()
while time.time() - t0 < 300:
    sinir = rng.choice((40, 50))
    oda = rng.choice((3, 4))
    bas = sorted(set(rng.randint(1, 4) for _ in range(rng.randint(2, 3))))
    hedef = sorted(set(rng.randint(9, sinir) for _ in range(3)))
    r = gercek(sinir, oda, bas, hedef, ust=9)
    if r is not None: ad.append((r, sinir, oda, bas, hedef))
ad.sort(reverse=True)
for a in ad[:8]: print(a)
json.dump(ad[:8], open('zor10b.json','w'))
