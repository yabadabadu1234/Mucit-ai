import sys
import numpy as onp
import autograd.numpy as np
from autograd import grad
from scipy.optimize import minimize

ISLEM = ["toplama", "çıkarma", "çarpma", "bölme"]


def kur(sinir, odaSayisi, baslangic, hedefler, an):
    boy = 2 + 4 + odaSayisi + 1
    c0 = np.array([float(baslangic[r]) if r < len(baslangic) else 0.0 for r in range(odaSayisi)])

    def aç(p):
        p = p.reshape(an, boy)
        return p[:, 0], p[:, 1], p[:, 2:6], p[:, 6:6 + odaSayisi], p[:, 6 + odaSayisi]

    def karisim(logit):
        üs = np.exp(logit - np.max(logit, axis=1, keepdims=True))
        return üs / np.sum(üs, axis=1, keepdims=True)

    def yumusakEnAz(uzaklik, beta):
        m = np.min(uzaklik)
        return m - np.log(np.sum(np.exp(-beta * (uzaklik - m)))) / beta

    def yörünge(p):
        x, y, wl, ql, el = aç(p)
        w = karisim(wl)
        q = karisim(ql)
        e = 1.0 / (1.0 + np.exp(-el))
        c = c0
        öncekiler = []
        tümü = [c0]
        z = []
        for t in range(an):
            yy = np.maximum(y[t], 1.0)
            zt = (w[t, 0] * (x[t] + y[t]) + w[t, 1] * np.abs(x[t] - y[t])
                  + w[t, 2] * (x[t] * y[t]) + w[t, 3] * (x[t] / yy))
            öncekiler.append(c)
            c = c + e[t] * q[t] * (zt - c)
            tümü.append(c)
            z.append(zt)
        return x, y, w, q, e, öncekiler, tümü, z

    def enerji(p, ağırlık):
        x, y, w, q, e, öncekiler, tümü, z = yörünge(p)
        beta = ağırlık["beta"]
        adım = np.sum(e)
        ayak = 0.0
        tam = 0.0
        sınırCezası = 0.0
        keskin = 0.0
        ikili = np.sum(e * (1.0 - e))
        for t in range(an):
            cz = öncekiler[t]
            ayak = ayak + e[t] * (yumusakEnAz((x[t] - cz) ** 2, beta) + yumusakEnAz((y[t] - cz) ** 2, beta))
            tam = tam + e[t] * (np.sin(np.pi * x[t]) ** 2 + np.sin(np.pi * y[t]) ** 2 + np.sin(np.pi * z[t]) ** 2)
            sınırCezası = sınırCezası + e[t] * (np.maximum(z[t] - sinir, 0.0) ** 2 + np.maximum(1.0 - z[t], 0.0) ** 2
                                                + np.maximum(x[t] - sinir, 0.0) ** 2 + np.maximum(1.0 - x[t], 0.0) ** 2
                                                + np.maximum(y[t] - sinir, 0.0) ** 2 + np.maximum(1.0 - y[t], 0.0) ** 2)
            keskin = keskin + e[t] * (-np.sum(w[t] * np.log(w[t] + 1e-12)) - np.sum(q[t] * np.log(q[t] + 1e-12)))
        hedef = 0.0
        for h in hedefler:
            d = np.concatenate([(c - h) ** 2 for c in tümü])
            hedef = hedef + yumusakEnAz(d, beta)
        return (ağırlık["adım"] * adım + ağırlık["ayak"] * ayak + ağırlık["hedef"] * hedef
                + ağırlık["tam"] * tam + ağırlık["ikili"] * ikili + ağırlık["sınır"] * sınırCezası + ağırlık["keskin"] * keskin)

    return boy, enerji, yörünge, aç


def başlat(an, boy, odaSayisi, sinir, baslangic):
    p = onp.zeros((an, boy))
    for t in range(an):
        p[t, 0] = baslangic[t % len(baslangic)] + 0.37 * ((t * 7) % 5)
        p[t, 1] = baslangic[(t + 1) % len(baslangic)] + 0.21 * ((t * 3) % 4)
        for i in range(4):
            p[t, 2 + i] = 0.3 * onp.sin(1.7 * t + 2.3 * i)
        for r in range(odaSayisi):
            p[t, 6 + r] = 0.3 * onp.sin(2.9 * t + 1.3 * r)
        p[t, 6 + odaSayisi] = 1.5
    return p.reshape(-1)


def oku(p, an, odaSayisi, aç, yörünge, baslangic, hedefler, sinir):
    x, y, w, q, e, öncekiler, tümü, z = yörünge(p)
    adımlar = []
    for t in range(an):
        if e[t] < 0.5:
            continue
        i = int(onp.argmax(w[t]))
        r = int(onp.argmax(q[t]))
        adımlar.append((t, i, int(round(float(x[t]))), int(round(float(y[t]))), r, float(e[t])))
    return adımlar


def doğrula(adımlar, odaSayisi, baslangic, hedefler, sinir):
    odalar = [baslangic[r] if r < len(baslangic) else None for r in range(odaSayisi)]
    görülen = set(v for v in odalar if v is not None)
    kayıt = []
    for (t, i, a, b, r, e) in adımlar:
        if a not in odalar or b not in odalar:
            kayıt.append((i, a, b, r, None, "girdi odalarda yok"))
            continue
        if i == 0:
            s = a + b
        elif i == 1:
            s = a - b if b < a else None
        elif i == 2:
            s = a * b
        else:
            s = a // b if b > 0 and a % b == 0 else None
        if s is None or s < 1 or s > sinir:
            kayıt.append((i, a, b, r, s, "sonuç geçersiz"))
            continue
        odalar[r] = s
        görülen.add(s)
        kayıt.append((i, a, b, r, s, "tamam"))
    eksik = [h for h in hedefler if h not in görülen]
    return kayıt, eksik, odalar


def coz(sinir, odaSayisi, baslangic, hedefler, an):
    boy, enerji, yörünge, aç = kur(sinir, odaSayisi, baslangic, hedefler, an)
    p = başlat(an, boy, odaSayisi, sinir, baslangic)
    aşamalar = [
        {"beta": 2.0, "adım": 0.02, "ayak": 1.0, "hedef": 6.0, "tam": 0.0, "sınır": 5.0, "keskin": 0.0, "ikili": 0.0},
        {"beta": 6.0, "adım": 0.05, "ayak": 3.0, "hedef": 10.0, "tam": 0.1, "sınır": 5.0, "keskin": 0.1, "ikili": 0.5},
        {"beta": 14.0, "adım": 0.10, "ayak": 8.0, "hedef": 14.0, "tam": 0.5, "sınır": 5.0, "keskin": 0.4, "ikili": 2.0},
        {"beta": 30.0, "adım": 0.15, "ayak": 20.0, "hedef": 20.0, "tam": 2.0, "sınır": 5.0, "keskin": 1.0, "ikili": 5.0},
        {"beta": 60.0, "adım": 0.20, "ayak": 40.0, "hedef": 40.0, "tam": 5.0, "sınır": 5.0, "keskin": 2.0, "ikili": 10.0},
    ]
    for ağırlık in aşamalar:
        f = lambda v: enerji(v, ağırlık)
        g = grad(f)
        sınırlar = []
        for t in range(an):
            sınırlar += [(1.0, float(sinir)), (1.0, float(sinir))] + [(None, None)] * (boy - 2)
        sonuç = minimize(f, p, jac=g, method="L-BFGS-B", bounds=sınırlar, options={"maxiter": 600})
        p = sonuç.x
    return p, yörünge, aç


if __name__ == "__main__":
    sinir = int(sys.argv[1])
    odaSayisi = int(sys.argv[2])
    baslangic = [int(v) for v in sys.argv[3].split(",")]
    hedefler = [int(v) for v in sys.argv[4].split(",")]
    an = int(sys.argv[5])
    p, yörünge, aç = coz(sinir, odaSayisi, baslangic, hedefler, an)
    adımlar = oku(p, an, odaSayisi, aç, yörünge, baslangic, hedefler, sinir)
    kayıt, eksik, odalar = doğrula(adımlar, odaSayisi, baslangic, hedefler, sinir)
    print("sinir", sinir, "oda", odaSayisi, "başlangıç", baslangic, "hedef", hedefler)
    for sıra, (i, a, b, r, s, durum) in enumerate(kayıt, 1):
        print(sıra, ISLEM[i], a, b, "-> oda", r + 1, "sonuç", s, durum)
    print("atılan adım", len(kayıt), "eksik hedef", eksik)
