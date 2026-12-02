import json,os,sys
sys.path.insert(0,'.')
import kok_sayfasi_yaz as K
def yama(k,ek):
    y='suallesmis/%s.json'%k
    t=json.load(open(y,encoding='utf-8'))
    for b in t['bloklar']:
        if b['kaynak'].startswith('Zemah'):
            b['cevap']=b['cevap'].rstrip()+' '+ek
    K.yaz(dict(kok=k,baslik_suali=t['baslik_suali'],bloklar=t['bloklar']))
    p='suallesmis/taslak/%s.json'%k
    if os.path.exists(p):
        tt=json.load(open(p,encoding='utf-8'))
        for b in tt['bloklar']:
            if b['kaynak'].startswith('Zemah') and (b.get('rol')=='zemahseri'):
                b['cevap']=b['cevap'].rstrip()+' '+ek
        json.dump(tt,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
