import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
K = os.path.join(HERE, '..', '..')
sys.path.insert(0, HERE)
import kok_sadelestir as KS

ADRES = re.compile(r'([^.\[\]]+)(?:\[(\d+)\])?')


def yol_coz(d, adres):
    parcalar = adres.split('.')
    kap = d
    for p in parcalar[:-1]:
        m = ADRES.fullmatch(p)
        kap = kap[m.group(1)]
        if m.group(2) is not None:
            kap = kap[int(m.group(2))]
    son = parcalar[-1]
    m = ADRES.fullmatch(son)
    return kap, m.group(1)


def duzgun(metin):
    durum = None
    acik = 0
    for c in metin:
        if c in '✅❌':
            if durum is None:
                durum = c
            elif durum == c:
                durum = None
            else:
                return False
        elif durum is None:
            acik += 1
    return durum is None and acik == 0


def calis(paket, yaz=False):
    sayac = collections.Counter()
    hatalar = []
    for f in sorted(glob.glob(os.path.join(paket, 'kokler', '*', '*.json'))):
        p = json.load(open(f, encoding='utf-8'))
        yol = os.path.join(Y.KELIME_KAYDI, p['dizin'], 'kokler', p['kok'] + '.json')
        d = json.load(open(yol, encoding='utf-8'), object_pairs_hook=collections.OrderedDict)
        degisti = False
        for o in p['ogeler']:
            kap, anahtar = yol_coz(d, o['adres'])
            ham = kap[anahtar].replace('✅', '').replace('❌', '')
            if o['metin'].replace('✅', '').replace('❌', '') != ham:
                hatalar.append((p['kok'], o['adres'], 'ham metin tutmuyor'))
                continue
            if not duzgun(o['metin']):
                hatalar.append((p['kok'], o['adres'], 'işaret düzensiz'))
                continue
            sayac['ogeler'] += 1
            sayac['karakter'] += len(ham)
            sayac['ehemmiyetsiz'] += sum(len(x) for x in re.findall('❌(.*?)❌', o['metin'], re.S))
            if yaz:
                kap[anahtar] = o['metin']
                degisti = True
        sayac['kok'] += 1
        if yaz and degisti:
            open(yol, 'w', encoding='utf-8').write(KS.okunur(d) + '\n')
    return sayac, hatalar


if __name__ == '__main__':
    s, h = calis(sys.argv[1], '--yaz' in sys.argv)
    print(dict(s), 'hata', len(h))
    for x in h[:10]:
        print(x)
