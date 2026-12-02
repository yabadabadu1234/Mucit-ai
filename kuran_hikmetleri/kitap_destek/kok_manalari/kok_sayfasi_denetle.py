import sys, json, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_yaz as K
import kok_sayfasi_taslak as T

YASAK_SUAL = ('müştak', 'kalıp', 'sınıf', 'söylen', 'kaç kere', 'kaç defa', 'hangi kelimeler')
DOLGU = ('bulunmadığından','bulunmamaktadır','eksik kaydı','uydurmaz','kaynak kaydının sınırlı','köken bilgisi çok sınırlı','hüküm yazılmaz','kayıt yoktur','kayıt vermez','anlam yoktur','ikinci kaynak','ikinci bir kaynak','bulunmaz;')
ARSIV = ('Kur\'ân\'da bu kökten',)

import difflib

ROL_SIRASI = ['sahne', 'dallanma', 'asil_hukum']
SON_ROL = ['asillik', 'yelpaze', 'zemahseri', 'girmeyen', 'uzlasma']

def benzer(a, b):
    x, y = a.split(), b.split()
    return sum(m.size for m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks()) / max(1, len(y))

def denetle(kok):
    yol = T.TASLAK / (kok + '.json')
    t = json.load(open(yol, encoding='utf-8'))
    ilk = T.taslak(kok)
    hata = []
    bs = t['baslik_suali'].strip()
    if bs == T.YAZ or '?' not in bs:
        hata.append('başlık suâl değil')
    if '(' not in bs:
        hata.append('başlıkta kökün harfleri parantez içinde yok')
    if len(t['bloklar']) != len(ilk['bloklar']):
        hata.append('blok sayısı %d, olması gereken %d' % (len(t['bloklar']), len(ilk['bloklar'])))
        return hata
    oto = {K.nfd(o['sual']): o for o in ilk['bloklar'] if o.get('otomatik')}
    bestelenen = [o for o in ilk['bloklar'] if not o.get('otomatik')]
    eslesti = set()
    SON_ROL_OLAN = [o for o in ilk['bloklar'] if o.get('rol') in SON_ROL]
    for i, b in enumerate(t['bloklar']):
        ad = 'blok %d' % i
        if b.get('cevap', '').strip() in ('', T.YAZ) or b.get('sual', '') in ('', T.YAZ) or b.get('kaynak', '') in ('', T.YAZ):
            hata.append('%s: yazılmamış' % ad); continue
        if not b['sual'].strip().endswith('?'):
            hata.append('%s: suâl "?" ile bitmiyor' % ad)
        if any(y in b['sual'].lower() for y in YASAK_SUAL):
            hata.append('%s: yasak bölüm: %s' % (ad, b['sual']))
        eslesen = [o for o in oto.values() if o['cevap'] and benzer(b['cevap'], o['cevap']) >= 0.9 and len(b['cevap'].split()) <= len(o['cevap'].split()) + 60]
        if eslesen:
            eslesti.update(K.nfd(o['sual']) for o in eslesen)
        elif i >= 3 and i < len(t['bloklar']) - len(SON_ROL_OLAN):
            hata.append('%s: kaynaktan alınan hiçbir bölümle eşleşmiyor (uydurma yahut bozulmuş): %s' % (ad, b['sual']))
    for k, o in oto.items():
        if k not in eslesti:
            hata.append('kaynaktan alınan bölüm eksik yahut bozulmuş: %s' % o['sual'])
    # bestelenen bölümlerin yeri ve boyu
    son = t['bloklar'][-(len(ilk['bloklar']) - len(ilk['bloklar'][:3]) - len([1 for o in ilk['bloklar'][3:] if o.get('otomatik')])):] if False else None
    for i in range(3):
        b = t['bloklar'][i]
        if len(b['cevap'].split()) < 60:
            hata.append('blok %d: %d kelime, en az 60' % (i, len(b['cevap'].split())))
    sonlar = [o for o in ilk['bloklar'] if o.get('rol') in SON_ROL]
    for o, b in zip(sonlar, t['bloklar'][len(t['bloklar']) - len(sonlar):]):
        asgari = 25 if o['rol'] == 'yelpaze' else 20 if o['rol'] in ('girmeyen', 'uzlasma') else 60
        if o['rol'] in ('yelpaze', 'zemahseri') and b['sual'] != o['sual']:
            hata.append('bu bölümün suâli değişmez: %s' % o['sual'])
        if len(b['cevap'].split()) < asgari:
            hata.append('%s bölümü %d kelime, en az %d' % (o['rol'], len(b['cevap'].split()), asgari))
    for i, b in enumerate(t['bloklar']):
        if not any(o.get('otomatik') and benzer(b['cevap'], o['cevap']) >= 0.9 for o in ilk['bloklar']):
            for d in DOLGU:
                if d in b['cevap']:
                    hata.append('blok %d: dolgu/süreç cümlesi: %s' % (i, d)); break
    import ek_bloklar as E
    for i, b in enumerate(t['bloklar']):
        if b.get('rol') == 'girmeyen' and b['kaynak'] != E.etiket_girmeyen(b['cevap'], kok):
            hata.append('blok %d: kaynak etiketi veriyle uyuşmuyor' % i)
        if b.get('rol') == 'uzlasma' and b['kaynak'] != E.etiket_uzlasma(t['bloklar']):
            hata.append('blok %d: kaynak etiketi veriyle uyuşmuyor' % i)
    return hata

if __name__ == '__main__':
    tamam = True
    for k in sys.argv[1:]:
        h = denetle(k)
        if h:
            tamam = False
            print(k, 'RED'); [print('  -', x) for x in h]
        else:
            t = json.load(open(T.TASLAK / (k + '.json'), encoding='utf-8'))
            n = K.yaz(dict(kok=k, baslik_suali=t['baslik_suali'], bloklar=[dict(sual=b['sual'], cevap=b['cevap'].strip(), kaynak=b['kaynak']) for b in t['bloklar']]))
            print(k, 'KABUL', n, 'blok yazıldı')
    sys.exit(0 if tamam else 1)
