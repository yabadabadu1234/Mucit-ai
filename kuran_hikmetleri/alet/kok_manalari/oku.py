import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kok_sayfasi_taslak as T, kok_sayfasi_yaz as K
for k in sys.argv[1:]:
    T.TASLAK.mkdir(exist_ok=True)
    t = T.taslak(k)
    json.dump(t, open(T.TASLAK/(k+'.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    d = K.kok_json(k)
    print('=====', k, '|', d.get('esas_manalar'), '|', d.get('sinif'))
    print('MEK', K.temiz(d['mekayis'][0].get('metin_tr', ''))[:1400] if d.get('mekayis') else None)
    print('CEBEL', K.temiz((d.get('cebel') or {}).get('mihveri_tr', ''))[:1300])
    z = d.get('zemahseri') or {}
    print('ZEM', json.dumps(z, ensure_ascii=False)[:3000])
    print('ETYA', K.temiz((d.get('etymarab') or {}).get('kok_maddesi_tr', ''))[:500], '|', (d.get('etymarab') or {}).get('anlam_tayfi_en'))
    print('VIKI', [x['metin'][:220] for x in (d.get('vikisozluk_etimolojiler') or []) if x.get('metin')])
    print('ROLLER', [b.get('rol') for b in t['bloklar'] if b.get('rol')], [b['sual'] for b in t['bloklar'] if b.get('otomatik')])
