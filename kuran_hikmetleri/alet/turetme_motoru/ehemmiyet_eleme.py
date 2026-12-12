import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import difflib
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(HERE, '..', '..')
sys.path.insert(0, HERE)
import kok_sadelestir as KS

ARAPCA = re.compile('[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]')
HAREKE = re.compile('[ً-ٰٟـۖ-ۭ]')
HARF_ESIT = {0x623: 0x627, 0x625: 0x627, 0x622: 0x627, 0x671: 0x627, 0x649: 0x64a, 0x629: 0x647, 0x624: 0x648, 0x626: 0x64a, 0x621: None}
LATIN_ESIT = str.maketrans({'â': 'a', 'î': 'i', 'û': 'u', 'ı': 'i', 'ş': 's', 'ç': 'c', 'ğ': 'g', 'ö': 'o', 'ü': 'u'})
KOK_YOL = {'kuranda_var': os.path.join(Y.KELIME_KAYDI, 'kuranda_var', 'kokler'), 'kuranda_yok': os.path.join(Y.KELIME_KAYDI, 'kuranda_yok', 'kokler')}


def isaretli_ayir(metin):
    parcalar = []
    durum = None
    tampon = []
    for c in metin:
        if c in '✅❌':
            if durum is None:
                if tampon:
                    parcalar.append((None, ''.join(tampon)))
                    tampon = []
                durum = c
            elif durum == c:
                parcalar.append((durum, ''.join(tampon)))
                tampon = []
                durum = None
            else:
                parcalar.append((durum, ''.join(tampon)))
                tampon = []
                durum = c
        else:
            tampon.append(c)
    if tampon:
        parcalar.append((durum, ''.join(tampon)))
    return parcalar


def akis(metin, yazi, etiket=None):
    sonuc = []
    for i, c in enumerate(metin):
        if yazi == 'ar':
            if not ARAPCA.search(c) or HAREKE.match(c):
                continue
            o = ord(c)
            if o in HARF_ESIT:
                if HARF_ESIT[o] is None:
                    continue
                c = chr(HARF_ESIT[o])
        else:
            c = unicodedata.normalize('NFC', c).lower().translate(LATIN_ESIT)
            if not (c.isalnum() and c.isascii()):
                continue
        sonuc.append((c, i if etiket is None else etiket[i]))
    return sonuc


def hizala(bizim, onlarin, asgari=4):
    a = ''.join(x[0] for x in bizim)
    b = ''.join(x[0] for x in onlarin)
    bagli = [False] * len(a)
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        if n >= asgari:
            for t in range(n):
                bagli[i + t] = True
    return bagli


def onlarin_akisi(isaretli, yazi):
    parcalar = isaretli_ayir(isaretli)
    metin = ''.join(p[1] for p in parcalar)
    etiket = []
    for d, t in parcalar:
        etiket += [d] * len(t)
    return [(c, e) for c, e in akis(metin, yazi, etiket)]


def alanlar_kamus(d, eser):
    L = (d.get('lugat') or {}).get(eser) or []
    out = []
    for m in L:
        if 'manalar' not in m:
            continue
        out.append((m, 'madde', True))
        if m.get('koken'):
            out.append((m, 'koken', False))
        for mn in m['manalar']:
            out.append((mn, 'tanim', False))
    return out


def deger(k, a):
    return k[a]


def karisik(metin):
    out = []
    for i, c in enumerate(metin):
        if ARAPCA.search(c):
            if HAREKE.match(c):
                continue
            o = ord(c)
            if o in HARF_ESIT:
                if HARF_ESIT[o] is None:
                    continue
                c = chr(HARF_ESIT[o])
            out.append((c, i))
        else:
            c = unicodedata.normalize('NFC', c).lower().translate(LATIN_ESIT)
            if c.isalnum() and c.isascii():
                out.append((c, i))
    return out


def oyla(bizim, onlarin, n):
    a = ''.join(x[0] for x in bizim)
    b = ''.join(x[0] for x in onlarin)
    harita = {}
    for j in range(len(b) - n + 1):
        harita.setdefault(b[j:j + n], []).append(j)
    oy = [set() for _ in a]
    for i in range(len(a) - n + 1):
        for j in harita.get(a[i:i + n], ()):
            for t in range(n):
                e = onlarin[j + t][1]
                if e is not None:
                    oy[i + t].add(e)
    sonuc = ['✅' if '✅' in o else ('❌' if '❌' in o else None) for o in oy]
    son = None
    for i in range(len(sonuc)):
        if sonuc[i] is None:
            j = i
            while j < len(sonuc) and sonuc[j] is None:
                j += 1
            onceki = sonuc[i - 1] if i else None
            sonraki = sonuc[j] if j < len(sonuc) else None
            if onceki is not None and onceki == sonraki:
                for t in range(i, j):
                    sonuc[t] = onceki
    return sonuc


def kaynak_isle(alanlar, isaretli):
    parcalar = isaretli_ayir(isaretli)
    onlarin = ''.join(p[1] for p in parcalar)
    etiket_o = []
    for d, t in parcalar:
        etiket_o += [d] * len(t)
    theirs = [(c, etiket_o[i]) for c, i in karisik(onlarin)]
    bizim = []
    for k, (kap, anahtar, _) in enumerate(alanlar):
        bizim += [(c, (k, i)) for c, i in karisik(kap[anahtar])]
    sonuc = oyla(bizim, theirs, 12)
    etiketler = [dict() for _ in alanlar]
    istatistik = {'bizim_karakter': 0, 'ehemmiyetli': 0, 'ehemmiyetsiz': 0, 'eslesmeyen': 0}
    for (c, (k, i)), e in zip(bizim, sonuc):
        etiketler[k][i] = e
        istatistik['bizim_karakter'] += 1
        istatistik['ehemmiyetli' if e == '✅' else ('ehemmiyetsiz' if e == '❌' else 'eslesmeyen')] += 1
    return etiketler, istatistik


NOKTALAMA = re.compile(r'^[\d;:()\[\]{}\-—"“”«»،,.]+$')


def temizle(metin, etiket):
    if not etiket:
        return metin
    adaylar = []
    for m in re.finditer(r'\S+', metin):
        x = sum(1 for i in range(m.start(), m.end()) if etiket.get(i) == '❌')
        y = sum(1 for i in range(m.start(), m.end()) if etiket.get(i) == '✅')
        adaylar.append((m.group(0), x > y))
    kalan = []
    for k, (t, sil) in enumerate(adaylar):
        if sil:
            continue
        if NOKTALAMA.match(t):
            komsu = (k and adaylar[k - 1][1]) or (k + 1 < len(adaylar) and adaylar[k + 1][1])
            if komsu or not re.search(r'\d', t) and t.strip('()[]{}"“”«»') == '':
                continue
        kalan.append(t)
    return ' '.join(kalan).strip(' ;:—-,')


def misal_ayikla(mn):
    iskelet = ''.join(c for c, _ in karisik(mn.get('tanim', '')))
    mis = [ms for ms in mn.get('misaller') or [] if all(not x or ''.join(c for c, _ in karisik(x)) in iskelet for x in ms)]
    if mis:
        mn['misaller'] = mis
    else:
        mn.pop('misaller', None)


def uygula(d, isaretli_kaynaklar):
    rapor = {}
    for ad, isaretli in isaretli_kaynaklar.items():
        if ad in ('Kamus', 'Vankulu', 'Luggat'):
            alanlar = alanlar_kamus(d, ad)
        elif ad == 'Mekâyîs':
            alanlar = [(m, a, None) for m in (d.get('mekayis') or []) for a in ('metin', 'metin_tr') if m.get(a)]
        elif ad == 'Cebel':
            c = d.get('cebel') or {}
            alanlar = [(c, a, None) for a in ('mihveri', 'mihveri_tr') if c.get(a)]
        else:
            continue
        if not alanlar:
            continue
        etiketler, ist = kaynak_isle(alanlar, isaretli)
        for (kap, anahtar, ro), e in zip(alanlar, etiketler):
            if not ro:
                kap[anahtar] = temizle(kap[anahtar], e)
        rapor[ad] = ist
    for eser in list((d.get('lugat') or {})):
        for m in d['lugat'][eser]:
            if 'manalar' in m:
                for mn in m['manalar']:
                    misal_ayikla(mn)
                m['manalar'] = [mn for mn in m['manalar'] if mn.get('tanim') or mn.get('misaller')]
                if not m.get('koken'):
                    m.pop('koken', None)
    return rapor


def kok_dosyasi(kok):
    for ad, yol in KOK_YOL.items():
        f = os.path.join(yol, kok + '.json')
        if os.path.exists(f):
            return f
    return None


def calis(ornek_yolu, yaz=False):
    o = json.load(open(ornek_yolu, encoding='utf-8'))
    f = kok_dosyasi(o['kok'])
    d = json.load(open(f, encoding='utf-8'), object_pairs_hook=__import__('collections').OrderedDict)
    onceki = len(json.dumps(d, ensure_ascii=False))
    rapor = uygula(d, o['sozlukler_isaretli'])
    sonra = len(json.dumps(d, ensure_ascii=False))
    if yaz:
        open(f, 'w', encoding='utf-8').write(KS.okunur(d) + '\n')
    return f, rapor, onceki, sonra, d


if __name__ == '__main__':
    f, rapor, a, b, d = calis(sys.argv[1], '--yaz' in sys.argv)
    print(f, a, b)
    for k, v in rapor.items():
        print(k, v)
