import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_taslak as T

ADLAR = (('EtymArab','EtymArab'),('Vikisözlük','Vikisözlük'),('Kamus','Kamus'),('Vankulu','Vankulu'),('Kubbealtı','Kubbealtı'),('Luggat','Luggat'),('Mekâyîs','Mekâyîs'),('İbn Fâris','Mekâyîs'),('Cebel','Cebel'),('Zemahşerî','Esâsü\'l-Belâğa'))

import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
KAYIT = Y.KELIME_KAYDI / 'kuranda_var' / 'kokler'

def veri_kaynaklari(kok):
    d = json.load(open(KAYIT / (kok + '.json'), encoding='utf-8'))
    return '; '.join(e for a, e in (('etymarab', 'EtymArab'), ('vikisozluk', 'Vikisözlük'), ('lugat', 'lügatler')) if d.get(a))

def etiket_girmeyen(metin, kok):
    r = []
    for a, e in ADLAR:
        if a in metin and e not in r:
            r.append(e)
    if not r:
        return veri_kaynaklari(kok) if kok else ''
    return '; '.join(r)

def etiket_uzlasma(bloklar):
    r = []
    for b in bloklar:
        s = b.get('sual', '')
        if b.get('rol') == 'zemahseri' and 'Esâsü\'l-Belâğa' not in r: r.append('Esâsü\'l-Belâğa')
        elif s.startswith('İbn Fâris ('):
            if 'Mekâyîs' not in r: r.append('Mekâyîs')
        elif s.startswith('Cebel') and 'Cebel' not in r: r.append('Cebel')
    if not r:
        m = [b for b in bloklar if b.get('rol') == 'uzlasma'][0]['cevap']
        return etiket_girmeyen(m, None) if any(a in m for a, _ in ADLAR) else ''
    return '; '.join(sorted(r, key=['Mekâyîs','Cebel',"Esâsü'l-Belâğa"].index))

def etiketle(t):
    for b in t['bloklar']:
        if b.get('rol') == 'girmeyen': b['kaynak'] = etiket_girmeyen(b['cevap'], t['kok'])
        if b.get('rol') == 'uzlasma': b['kaynak'] = etiket_uzlasma(t['bloklar'])
    return t

def ek(kok, gecis, girmeyen, uzlasma):
    p = T.TASLAK / (kok + '.json')
    t = json.load(open(p, encoding='utf-8'))
    t['bloklar'] = [b for b in t['bloklar'] if b.get('rol') not in ('girmeyen', 'uzlasma')]
    for b in t['bloklar']:
        if b.get('rol') == 'dallanma' and gecis not in b['cevap']:
            b['cevap'] = b['cevap'].rstrip() + ' ' + gecis
    t['bloklar'].append(dict(sual='Bu sahneye girmeyen manalar hangileridir?', cevap=girmeyen, kaynak=etiket_girmeyen(girmeyen, kok), rol='girmeyen'))
    t['bloklar'].append(dict(sual='İbn Fâris, Cebel ve Zemahşerî bu kökte nerede birleşir, nerede ayrılır?', cevap=uzlasma, kaynak='', rol='uzlasma'))
    etiketle(t)
    json.dump(t, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
