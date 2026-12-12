import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_yaz as K

YAZ = 'YAZILACAK'
TASLAK = K.CIKTI / 'taslak'
ATLA = TASLAK / '_atla.json'

def atlanan(kok):
    try:
        return set(json.load(open(ATLA, encoding='utf-8')).get(kok, []))
    except Exception:
        return set()

def lemma_bloklari(d):
    kullanildi = set()
    bloklar = []
    for eser in K.KELIME_SIRASI:
        for i, m in enumerate((d.get('lugat') or {}).get(eser, [])):
            if (eser, i) in kullanildi or not m.get('kelime'):
                continue
            anahtar = K.nfd(m['kelime'][0])
            parca, kaynak = [], []
            okunus = None
            for e2 in K.KELIME_SIRASI:
                for j, m2 in enumerate((d.get('lugat') or {}).get(e2, [])):
                    if (e2, j) in kullanildi:
                        continue
                    if anahtar in [K.nfd(x) for x in (m2.get('kelime') or [])]:
                        t = K.madde_metni(m2)
                        kullanildi.add((e2, j))
                        if t:
                            parca.append('%s: %s' % (e2, t)); kaynak.append(e2)
                        okunus = okunus or m2.get('okunus')
            if parca:
                ar = m['kelime'][0]
                ad = (okunus or '').strip()
                ad = ad[:1].upper() + ad[1:] if ad else ''
                sual = '%s (%s) ne demektir?' % (ad, ar) if ad else '%s ne demektir?' % ar
                bloklar.append(dict(sual=sual, cevap=' '.join(parca), kaynak='; '.join(dict.fromkeys(kaynak)), otomatik=True))
    return bloklar

def taslak(kok):
    d = K.kok_json(kok)
    B = []
    B.append(dict(sual=YAZ, cevap=YAZ, kaynak='Mekâyîs; Cebel', rol='sahne'))
    B.append(dict(sual='Bu tek sahneden hangi anlamlar dallanır?', cevap=YAZ, kaynak='esas_manalar; Mekâyîs; lügatler', rol='dallanma'))
    B.append(dict(sual=YAZ, cevap=YAZ, kaynak=YAZ, rol='asil_hukum'))
    for x in d.get('mekayis') or []:
        t = K.temiz(x.get('metin_tr') or '')
        if t:
            B.append(dict(sual='İbn Fâris (Mekâyîs) bu köke dair ne söyler?', cevap=t, kaynak='Mekâyîs', otomatik=True))
    c = d.get('cebel')
    if c:
        t = K.temiz(c.get('mihveri_tr') or '')
        if t:
            B.append(dict(sual='Cebel bu kökün çekirdek manasını nasıl açıklar?', cevap=t, kaynak='Cebel', otomatik=True))
    B += lemma_bloklari(d)
    if any((x.get('metin') or '').strip() for x in d.get('vikisozluk_etimolojiler') or []):
        B.append(dict(sual=YAZ, cevap=YAZ, kaynak='Vikisözlük; EtymArab', rol='asillik'))
    if K.temiz((d.get('etymarab') or {}).get('kok_maddesi_tr', '')) or (d.get('etymarab') or {}).get('anlam_tayfi_en'):
        B.append(dict(sual='Bu kökün Arapçadaki mânâ yelpazesi nedir?', cevap=YAZ, kaynak='EtymArab', rol='yelpaze'))
    z = d.get('zemahseri')
    if z and any(k != 'durum' for k in z):
        B.append(dict(sual='Zemahşerî bu kökü nasıl açıklar?', cevap=YAZ, kaynak='Zemahşerî (çeviri)', rol='zemahseri'))
    B = [b for b in B if b.get('rol') not in atlanan(kok)]
    try:
        kayitli = json.load(open(TASLAK / (kok + '.json'), encoding='utf-8'))['bloklar']
    except Exception:
        kayitli = []
    for r in ('girmeyen', 'uzlasma'):
        if any(b.get('rol') == r for b in kayitli):
            B.append(dict(sual=YAZ, cevap=YAZ, kaynak=YAZ, rol=r))
    return dict(kok=kok, baslik_suali=YAZ, bloklar=B)

if __name__ == '__main__':
    TASLAK.mkdir(exist_ok=True)
    for k in sys.argv[1:]:
        t = taslak(k)
        (TASLAK / (k + '.json')).write_text(json.dumps(t, ensure_ascii=False, indent=1), encoding='utf-8')
        print(k, len(t['bloklar']), sum(1 for b in t['bloklar'] if b['cevap'] == YAZ), 'yazılacak')
