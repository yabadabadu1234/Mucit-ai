import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_taslak as T

def ek(kok, gecis, girmeyen, uzlasma):
    p = T.TASLAK / (kok + '.json')
    t = json.load(open(p, encoding='utf-8'))
    t['bloklar'] = [b for b in t['bloklar'] if b.get('rol') not in ('girmeyen', 'uzlasma')]
    for b in t['bloklar']:
        if b.get('rol') == 'dallanma' and gecis not in b['cevap']:
            b['cevap'] = b['cevap'].rstrip() + ' ' + gecis
    t['bloklar'].append(dict(sual='Bu sahneye girmeyen manalar hangileridir?', cevap=girmeyen, kaynak='EtymArab; Vikisözlük; lügatler', rol='girmeyen'))
    t['bloklar'].append(dict(sual='İbn Fâris, Cebel ve Zemahşerî bu kökte nerede birleşir, nerede ayrılır?', cevap=uzlasma, kaynak='Mekâyîs; Cebel; Esâsü\'l-Belâğa', rol='uzlasma'))
    json.dump(t, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
