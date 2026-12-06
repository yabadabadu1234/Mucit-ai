import math, random
import numpy as np

ODA = 48
ISLEMLER = ("topla", "cikar", "carp", "bol")

def asallar(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

class Kafes:
    def __init__(self, sinir):
        self.N = sinir
        self.P = asallar(sinir)
        self.lnP = np.array([math.log(p) for p in self.P])
        self.ust = math.log(sinir)

    def us_vektoru(self, x):
        e = np.zeros(len(self.P), dtype=np.int64)
        for i, p in enumerate(self.P):
            while x % p == 0:
                x //= p
                e[i] += 1
        return e

    def deger(self, e):
        v = 1
        for p, k in zip(self.P, e):
            v *= p ** int(k)
        return v

    def basit_icinde(self, e):
        return bool(np.all(e >= 0)) and float(e @ self.lnP) <= self.ust + 1e-9

    def adim_okuma(self, islem, xa, xb):
        if islem == "topla":
            xr = xa + xb
            return xr if 1 <= xr <= self.N else None
        if islem == "cikar":
            if not (xb < xa):
                return None
            xr = xa - xb
            return xr if 1 <= xr <= self.N else None
        ea, eb = self.us_vektoru(xa), self.us_vektoru(xb)
        if islem == "carp":
            er = ea + eb
            return self.deger(er) if self.basit_icinde(er) else None
        er = ea - eb
        return self.deger(er) if self.basit_icinde(er) else None

    def durum_sifir(self, baslangic):
        D = np.zeros((ODA, self.N + 1), dtype=np.int8)
        for i, v in enumerate(baslangic):
            D[i, v] = 1
        return D

    def komut_uygula(self, D, komut):
        islem, a, b, y = komut
        ua, ub = D[a], D[b]
        if ua.sum() != 1 or ub.sum() != 1:
            return None
        xa, xb = int(np.argmax(ua)), int(np.argmax(ub))
        xr = self.adim_okuma(islem, xa, xb)
        if xr is None:
            return None
        Y = D.copy()
        Y[y, :] = 0
        Y[y, xr] = 1
        return Y, xr
