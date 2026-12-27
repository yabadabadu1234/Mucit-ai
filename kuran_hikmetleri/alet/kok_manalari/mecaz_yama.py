import json,os,sys
sys.path.insert(0,'.')
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import kok_sayfasi_yaz as K
def yama(k,ek):
    y=str(Y.KOK_MADDELERI / ('%s.json'%k))
    t=json.load(open(y,encoding='utf-8'))
    for b in t['bloklar']:
        if b['kaynak'].startswith('Zemah'):
            b['cevap']=b['cevap'].rstrip()+' '+ek
    K.yaz(dict(kok=k,baslik_suali=t['baslik_suali'],bloklar=t['bloklar']))
    p=str(Y.KOK_MADDELERI / 'taslak' / ('%s.json'%k))
    if os.path.exists(p):
        tt=json.load(open(p,encoding='utf-8'))
        for b in tt['bloklar']:
            if b['kaynak'].startswith('Zemah') and (b.get('rol')=='zemahseri'):
                b['cevap']=b['cevap'].rstrip()+' '+ek
        json.dump(tt,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
