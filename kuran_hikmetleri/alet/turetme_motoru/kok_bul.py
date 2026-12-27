import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import re, glob, os, json, collections
import kok_uyum as U

K = os.path.join(Y.KELIME_KAYDI)
SHADDA = 'ّ'


def genislet(s):
    return re.sub('(.)' + SHADDA, r'\1\1', s)


def hazirla(w):
    w = U.norm(genislet(w))
    if w.startswith('ال') and len(w) > 3:
        w = w[2:]
    return w


def sinif(c):
    return 'Z' if c in U.ZAYIF else c


HEM = set('أإؤئء')


def kat(c):
    return 'ء' if c in HEM else c


def puan(r, w):
    gl = [kat(c) for c in U.TASHKIL.sub('', r)]
    ww = [kat(c) for c in w]
    ceza = 0
    i = 0
    for c in ww:
        if i >= len(gl):
            break
        if c == gl[i]:
            i += 1
        elif gl[i] in 'ويا' and c in 'ويا' and not (gl[i] == 'ا' and False):
            pass
    # açgözlü eşleştirme: harfi harfine, değilse zayıf ikame
    j = 0
    ceza = 0
    for g in gl:
        k = j
        while k < len(ww) and ww[k] != g:
            k += 1
        if k < len(ww):
            j = k + 1
            continue
        if g in 'ويا':
            k = j
            while k < len(ww) and ww[k] not in 'ويا':
                k += 1
            if k < len(ww):
                j = k + 1
                ceza += 1
                continue
            ceza += 2
            continue
        return None
    return ceza


def evren():
    ev = []
    for dz in ('kuranda_var', 'kuranda_yok'):
        for f in glob.glob(os.path.join(K, dz, 'kokler', '*.json')):
            k = os.path.basename(f)[:-5]
            ev.append((k, dz, U.norm(k)))
    return ev


def adaylar(ev, metin):
    sonuc = []
    for w0 in U.baslik_kelimeleri(metin):
        w1 = hazirla(w0)
        w2 = U.norm(w0)
        w2 = w2[2:] if w2.startswith('ال') and len(w2) > 3 else w2
        if len(w2) < 2:
            continue
        for k, dz, r in ev:
            if len(r) < 3:
                continue
            w = w1 if any(r[i] == r[i + 1] for i in range(len(r) - 1)) else w2
            ww = [kat(c) for c in w]
            if kat(r[0]) == 'ء' and 'ء' not in ww and 'ا' not in ww:
                continue
            ceza = puan(r, w)
            if ceza is None:
                continue
            sonuc.append((ceza, len(r) != 3, len(w) - len(r), 0 if dz == 'kuranda_var' else 1, k, dz))
    sonuc.sort()
    return sonuc


def karar(sonuc):
    if not sonuc:
        return None
    en = sonuc[0]
    if en[0] > 1:
        return None
    es = [x for x in sonuc if x[:3] == en[:3]]
    if len(es) == 1:
        return en
    v = [x for x in es if x[3] == 0]
    if len(v) == 1:
        return v[0]
    return None
