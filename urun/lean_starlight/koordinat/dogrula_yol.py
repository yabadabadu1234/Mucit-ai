ODA = 48
def isl(sinir, i, a, b):
    ev = lambda s: 1 <= s <= sinir
    if i == "topla": return a + b if ev(a + b) else None
    if i == "cikar": return a - b if b < a and ev(a - b) else None
    if i == "carp": return a * b if ev(a * b) else None
    return a // b if b > 0 and a % b == 0 and ev(a // b) else None
def calistir(sinir, bas, prog, oda_say=2):
    oda = [None] * oda_say
    for i, v in enumerate(bas): oda[i] = v
    son = []
    for (i, a, b, y) in prog:
        r = isl(sinir, i, oda[a], oda[b]); assert r is not None, (i, a, b, oda)
        oda[y] = r; son.append(r)
    return oda, son
