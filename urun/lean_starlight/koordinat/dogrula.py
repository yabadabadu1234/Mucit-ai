import random, sys
import numpy as np
from kafes import Kafes, ISLEMLER, ODA

def lean_islem(sinir, i, a, b):
    ev = lambda s: 1 <= s <= sinir
    if i == "topla": return a + b if ev(a + b) else None
    if i == "cikar": return a - b if b < a and ev(a - b) else None
    if i == "carp": return a * b if ev(a * b) else None
    return a // b if b > 0 and a % b == 0 and ev(a // b) else None

def lean_calistir(sinir, bas, program):
    oda = [None] * ODA
    for i, v in enumerate(bas): oda[i] = v
    sonuclar = []
    for (i, a, b, y) in program:
        if oda[a] is None or oda[b] is None: return None
        r = lean_islem(sinir, i, oda[a], oda[b])
        if r is None: return None
        oda[y] = r; sonuclar.append(r)
    return oda, sonuclar

rng = random.Random(11)
# 1) yasallik: zincirdeki koşulların kafes (koni ve yarı-uzay) ölçüsüyle Lean ölçüsü her (op,a,b)'de aynı mı
sapma = 0; say = 0
for sinir in (7, 12, 30, 47, 60, 97, 120):
    K = Kafes(sinir)
    for i in ISLEMLER:
        for a in range(1, sinir + 1):
            for b in range(1, sinir + 1):
                say += 1
                if K.adim_okuma(i, a, b) != lean_islem(sinir, i, a, b): sapma += 1
print("yasallik ve sonuç: karşılaştırılan üçlü", say, "sapma", sapma)

# 2) koşu: rastgele programlar, 48 oda, tam durum matrisi Lean koşusuyla bire bir mi
sapma = 0; denenen = 0; gecerli = 0; adimlar = 0
for _ in range(3000):
    sinir = rng.choice((10, 24, 50, 100))
    K = Kafes(sinir)
    n0 = rng.randint(1, 48)
    bas = [rng.randint(1, sinir) for _ in range(n0)]
    L = rng.randint(1, 40)
    prog = [(rng.choice(ISLEMLER), rng.randrange(min(n0 + 6, 48)), rng.randrange(min(n0 + 6, 48)), rng.randrange(min(n0 + 6, 48))) for _ in range(L)]
    denenen += 1
    D = K.durum_sifir(bas)
    ok = True; sonuc_k = []
    for k in prog:
        t = K.komut_uygula(D, k)
        if t is None: ok = False; break
        D, r = t; sonuc_k.append(r)
    ref = lean_calistir(sinir, bas, prog)
    if (ref is None) != (not ok): sapma += 1; continue
    if ref is not None:
        gecerli += 1; adimlar += len(prog)
        oda, sonuclar = ref
        yeniden = [None if D[i].sum() == 0 else int(np.argmax(D[i])) for i in range(48)]
        if yeniden != oda or sonuclar != sonuc_k: sapma += 1
print("koşu: denenen", denenen, "tam geçerli", gecerli, "geçerli adım toplamı", adimlar, "sapma", sapma)

# 3) geçerli uzun programlar: Lean kuralına göre meşru komutlar rastgele seçilir, kafes koşusu bire bir mi
sapma = 0; adimlar = 0; deneme = 1500
for _ in range(deneme):
    sinir = rng.choice((20, 60, 200))
    K = Kafes(sinir)
    n0 = rng.randint(1, 48)
    bas = [rng.randint(1, min(sinir, 12)) for _ in range(n0)]
    oda = [None] * 48
    for i, v in enumerate(bas): oda[i] = v
    prog = []
    for _ in range(rng.randint(5, 60)):
        dolu = [i for i in range(48) if oda[i] is not None]
        for _ in range(40):
            i = rng.choice(ISLEMLER); a = rng.choice(dolu); b = rng.choice(dolu)
            r = lean_islem(sinir, i, oda[a], oda[b])
            if r is not None:
                y = rng.randrange(48); oda[y] = r; prog.append((i, a, b, y)); break
    D = K.durum_sifir(bas); ok = True
    for k in prog:
        t = K.komut_uygula(D, k)
        if t is None: ok = False; break
        D = t[0]
    yeniden = [None if D[i].sum() == 0 else int(np.argmax(D[i])) for i in range(48)]
    adimlar += len(prog)
    if not ok or yeniden != oda: sapma += 1
print("geçerli programlar: deneme", deneme, "adım toplamı", adimlar, "sapma", sapma)
