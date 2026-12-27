import random, sys, io, contextlib
sys.path.insert(0, '/home/user/Mucit-ai/urun/lean_starlight/gemini_sinama')
import gemini_tur35 as G
from gercek_bfs import sinirsiz, gercek

def gemini_adim(sinir, bas, hedef, oda, ust=5):
    G.islemSayaci.update({"kayanNokta": 0, "daraltma": 0, "svd": 0})
    mps = G.tekilUrunMps(sinir, sorted(set(bas)))
    if hedef in bas: return 0
    for k in range(1, ust + 1):
        mps, _ = G.hamiltonyenUygulaMps(mps, sinir, azamiBag=400, esik=1e-12)
        g = G.kimyasalPotansiyelliHedefGenligi(mps, hedef, oda)
        if g > 1e-9: return k
    return None

rng = random.Random(21)
sap = 0; say = 0; atlanan = 0; coz = 0
for _ in range(60):
    sinir = rng.choice((20, 40, 60))
    bas = [rng.randint(1, 6) for _ in range(rng.randint(1, 3))]
    hedef = rng.randint(2, sinir)
    ger = sinirsiz(sinir, bas, [hedef])
    if ger is None or ger > 5: atlanan += 1; continue
    try:
        g = gemini_adim(sinir, bas, hedef, 48)
    except Exception as e:
        coz += 1; print("COKTU", sinir, bas, hedef, "gercek", ger, type(e).__name__, e); continue
    say += 1
    if g != ger:
        sap += 1; print("SAPMA", sinir, bas, hedef, "gemini", g, "gercek", ger)
print("oda 48 tek hedef (<=5 adim): denenen", say, "sapma", sap, "cokme", coz, "atlanan", atlanan)

# oda sınırı ve ezme: tek hedef, oda 2 ve 3
sap = 0; say = 0
for _ in range(40):
    sinir = rng.choice((20, 30))
    oda = rng.choice((2, 3))
    bas = [rng.randint(1, 4) for _ in range(rng.randint(1, 2))]
    hedef = rng.randint(5, sinir)
    ger = gercek(sinir, oda, bas, [hedef], ust=8)
    if ger is None or ger > 5: continue
    try:
        g = gemini_adim(sinir, bas, hedef, oda)
    except Exception as e:
        print("ODA COKTU", sinir, oda, bas, hedef, "gercek", ger, type(e).__name__); continue
    say += 1
    if g != ger:
        sap += 1
        if sap <= 8: print("ODA SAPMA", sinir, "oda", oda, bas, hedef, "gemini", g, "gercek", ger)
print("oda 2-3 tek hedef: denenen", say, "sapma", sap)
