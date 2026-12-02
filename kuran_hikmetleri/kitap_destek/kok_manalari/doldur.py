import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_taslak as T, kok_sayfasi_denetle as D

def doldur(kok, baslik, sahne, dallanma, asil, asillik, yelpaze, zemahseri, sahne_k=None, dallanma_k=None):
    p = T.TASLAK / (kok + '.json')
    t = json.load(open(p, encoding='utf-8'))
    t['baslik_suali'] = baslik
    for b in t['bloklar']:
        r = b.get('rol')
        if r == 'sahne':
            b['sual'], b['cevap'] = sahne[0], sahne[1]
            if sahne_k: b['kaynak'] = sahne_k
        elif r == 'dallanma':
            b['cevap'] = dallanma
            if dallanma_k: b['kaynak'] = dallanma_k
        elif r == 'asil_hukum': b['sual'], b['cevap'], b['kaynak'] = asil
        elif r == 'asillik': b['sual'], b['cevap'] = asillik[0], asillik[1]
        elif r == 'yelpaze': b['cevap'] = yelpaze
        elif r == 'zemahseri': b['cevap'] = zemahseri
    json.dump(t, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    h = D.denetle(kok)
    print(kok, h or 'KABUL')
    return not h
