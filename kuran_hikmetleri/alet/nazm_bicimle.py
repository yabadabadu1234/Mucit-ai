"""Nazm dosyalarını (eser/nazm_elle/*.json) okunur biçimde yazar: her blok ve her kelime bir satırdır.

Muhteva değişmez; her dosya yazılmadan evvel yeni metnin JSON olarak eskisine eşit olduğu yoklanır.
Kullanım (kuran_hikmetleri/ içinden):
    python3 alet/nazm_bicimle.py          # yalnız yoklar, boyutları söyler
    python3 alet/nazm_bicimle.py --yaz    # dosyaları yeniden yazar
"""
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import json,glob,sys
def c(x): return json.dumps(x,ensure_ascii=False,separators=(', ',': '))
def yaz(d):
    o=['{']; ust=list(d.items())
    for n,(k,v) in enumerate(ust):
        son=',' if n<len(ust)-1 else ''
        if k=='ayetler' and isinstance(v,list):
            o.append(f' {c(k)}: [')
            for m,a in enumerate(v):
                o.append('  {'); ak=list(a.items())
                for j,(ka,va) in enumerate(ak):
                    s2=',' if j<len(ak)-1 else ''
                    if isinstance(va,list) and va and all(isinstance(e,dict) for e in va):
                        o.append(f'   {c(ka)}: [')
                        o+= [f'    {c(e)}'+(',' if q<len(va)-1 else '') for q,e in enumerate(va)]
                        o.append('   ]'+s2)
                    else: o.append(f'   {c(ka)}: {c(va)}'+s2)
                o.append('  }'+(',' if m<len(v)-1 else ''))
            o.append(' ]'+son)
        else: o.append(f' {c(k)}: {c(v)}'+son)
    o.append('}')
    return '\n'.join(o)+'\n'
toplam_eski=toplam_yeni=0
for f in sorted(glob.glob(str(Y.NAZM_ELLE / '*.json'))):
    ham=open(f,encoding='utf-8').read(); d=json.loads(ham)
    y=yaz(d); assert json.loads(y)==d, f
    assert list(json.loads(y).keys())==list(d.keys())
    toplam_eski+=len(ham.encode()); toplam_yeni+=len(y.encode())
    if '--yaz' in sys.argv: open(f,'w',encoding='utf-8').write(y)
print(toplam_eski,toplam_yeni)
