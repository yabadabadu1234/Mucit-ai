import random, time, json
from gercek_bfs import sinirsiz, gercek
# (1) oda sınırı: zor on örnekten oda=2,3 olanlar için oda sınırsız gerçek ile oda'lı gerçek
zor = json.load(open('zor10.json')) + json.load(open('zor10b.json'))
for r, sinir, oda, bas, hedef in zor[:6] + zor[10:12]:
    t = time.time()
    try:
        s = sinirsiz(sinir, bas, hedef)
    except MemoryError:
        s = 'bellek'
    print("sinir", sinir, "oda", oda, bas, hedef, "oda'li gercek", r, "oda sinirsiz", s, "sure %.0f" % (time.time()-t), flush=True)
