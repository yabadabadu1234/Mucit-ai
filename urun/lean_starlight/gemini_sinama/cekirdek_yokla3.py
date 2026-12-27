import random, time
from gercek_bfs import sinirsiz
from cekirdek_yokla import cekirdekli
rng = random.Random(9); t0 = time.time(); n = 0
while n < 8 and time.time()-t0 < 420:
    sinir = 24
    bas = [rng.randint(1, 3)]
    hedef = sorted(set(rng.randint(7, sinir) for _ in range(4)))
    if len(hedef) < 4: continue
    gt = sinirsiz(sinir, bas, hedef)
    if gt is None: continue
    en = cekirdekli(sinir, bas, hedef, 4)
    kmin = min((k for k, v in en.items() if v == gt), default=">4")
    n += 1
    print(bas, hedef, "gercek", gt, "en_az_ekstra_paylasilan", kmin, dict(sorted(en.items())), flush=True)
