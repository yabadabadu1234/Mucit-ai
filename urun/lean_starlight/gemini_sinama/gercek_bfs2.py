import random, sys
from gercek_bfs import sinirsiz, gercek
rng = random.Random(int(sys.argv[4]))
sinir = int(sys.argv[1]); oda = int(sys.argv[2]); deneme = int(sys.argv[3])
ayri = 0
for _ in range(deneme):
    adet = rng.randint(1, min(oda, 2))
    bas = [rng.randint(1, 4) for _ in range(adet)]
    hedef = [rng.randint(5, sinir) for _ in range(rng.randint(2, 3))]
    u = sinirsiz(sinir, bas, hedef)
    g = gercek(sinir, oda, bas, hedef, ust=14)
    if u != g:
        ayri += 1
        print(bas, hedef, "sinirsiz", u, "gercek", g)
print("oda", oda, "sinir", sinir, "deneme", deneme, "ayrilan", ayri)
