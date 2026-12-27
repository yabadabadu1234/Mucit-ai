import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import json,glob,re,collections,os,sys
import os
K=os.path.join(Y.KELIME_KAYDI, 'kuranda_var','kokler')+'/'
AR=re.compile('[؀-ۿ]')
def bloklar(m):
    o=[];d=None;t=[]
    for c in m:
        if c in '✅❌':
            if d is None: d=c
            else: o.append((d,''.join(t))); t=[]; d=None
        else: t.append(c)
    return o
def ogeler():
    for f in sorted(glob.glob(K+'*.json')):
        d=json.load(open(f,encoding='utf-8')); k=os.path.basename(f)[:-5]
        for e,L in (d.get('lugat') or {}).items():
            for i,m in enumerate(L):
                if 'manalar' in m:
                    if m.get('koken'): yield k,e+' koken',m['koken']
                    for mn in m['manalar']:
                        if mn.get('tanim'): yield k,e+' tanim',mn['tanim']
                elif m.get('metin'): yield k,e+' metin',m['metin']
        for m in d.get('mekayis') or []:
            for a in('baslik_tr','metin_tr'):
                if m.get(a): yield k,'mekayis '+a,m[a]
        c=(d.get('cebel') or {}).get('mihveri_tr')
        if c: yield k,'cebel',c
        ea=d.get('etymarab') or {}
        for a in('temiz','kok_maddesi_tr'):
            if ea.get(a): yield k,'etym '+a,ea[a]
H=collections.defaultdict(lambda: collections.Counter()); EX=collections.defaultdict(list)
def say(h,kat,ornek):
    H[h][kat]+=1
    if len(EX[h])<4: EX[h].append((kat,ornek[:160]))
cakisma=collections.defaultdict(lambda: collections.Counter())
n=0
ZAYIF=re.compile(r'(fethiyle|kesriyle|zammıyla|sükûnuyla|teşdîdiyle|tahfîfiyle|vezni|vezn-i|fethateyn|zammeteyn|kesreteyn|bâbından)')
TANIM=re.compile(r'(manâsınadır|manâsınadir|demektir|ibârettir|ibarettir|manâsına|manasına)')
BAG=('ve ','ile ','ki ','ya ','veya ','ise ','de ','da ','lâkin ','amma ','nitekim ')
for k,kat,m in ogeler():
    n+=1; B=bloklar(m)
    if not B: continue
    ham=m.replace('✅','').replace('❌','')
    # 1 kelime ortası kesik
    for i in range(len(m)-1):
        pass
    for mm in re.finditer(r'(?<=[^\W\d_])[✅❌](?=[^\W\d_])',m): say('H1 kelime ortasından kesik',kat,m[max(0,mm.start()-25):mm.start()+25]); break
    ev=[t for d,t in B if d=='✅']; ok=[t for d,t in B if d=='❌']
    ey=' '.join(x.strip() for x in ev)
    # 2 ✅ parçası yalnız noktalama/rakam/boşluk
    for t in ev:
        if not re.search(r'[^\W\d_]',t): say('H2 ✅ parçası harfsiz (yalnız noktalama/rakam)',kat,m[:0]+repr(t)); break
    # 3 dengesiz parantez/tırnak ✅ birleşiminde
    for a,b in('()','[]'),('“”'[0:2]),('«»'):
        if ey.count(a)!=ey.count(b): say('H3 ✅ metninde dengesiz %s%s'%(a,b),kat,ey); break
    # 4 ✅ içinde vezin/hareke tarifi
    if ZAYIF.search(ey): say('H4 ✅ içinde hareke/vezin tarifi kalmış',kat,ZAYIF.search(ey).group(0)+' :: '+ey)
    # 5 ❌ içinde tanım cümlesi
    for t in ok:
        if TANIM.search(t) and len(t)>25: say('H5 ❌ içinde tanım cümlesi (manâsınadır…)',kat,t); break
    # 6 ✅ boş / hepsi ❌
    if not ey.strip(): say('H6 öğenin tamamı ❌ (hiç ✅ yok)',kat,ham)
    # 7 öğenin tamamı ✅ ama uzun Arapça yığını / yukâlu
    if not ok and re.search(r'yukâlu|Yukâlu|Kâleş-şârih|Kâlel-',ham): say('H7 ❌ hiç yok ama yukâlu/Kâle… var',kat,ham)
    # 8 ✅ parçası bağlaçla bitiyor / bağlaçla başlıyor
    for t in ev:
        s=t.strip()
        if re.search(r'(^|\s)(ve|ile|ki|veya|ya|için|gibi)$',s) and len(s)>8: say('H8 ✅ parçası bağlaçla bitiyor',kat,s[-60:]); break
    for t in ev[1:]:
        s=t.strip()
        if s.startswith(('ve ','ile ','ki ')) and False: pass
    # 9 ✅ içinde boş/artık işaret
    if re.search(r'\(\s*\)|\[\s*\]|,\s*,|;\s*;|\.\s*\.(?!\.)',ey): say('H9 ✅ birleşiminde boş parantez/çift noktalama',kat,ey)
    # 10 parça sayısı aşırı (titreşim)
    if len(B)>=14: say('H10 aşırı parçalanma (≥14 blok)',kat,ham)
    # 11 çok kısa ✅ parçası (≤2 harf) iki ❌ arasında
    for i in range(1,len(B)-1):
        if B[i][0]=='✅' and B[i-1][0]=='❌' and B[i+1][0]=='❌' and len(re.sub(r'\W','',B[i][1]))<=2 and B[i][1].strip(): say('H11 iki ❌ arasında 1-2 harflik ✅ kırıntısı',kat,B[i-1][1][-15:]+'|'+B[i][1]+'|'+B[i+1][1][:15]); break
    # 12 Arapça ✅ ama Latin okunuş ❌ (veya tersi)
    for i in range(len(B)-1):
        a,b=B[i],B[i+1]
        if a[0]!=b[0] and AR.search(a[1]) and re.match(r'\s*\[[^\]]+\]',b[1]) : say('H12 Arapça kelime ile köşeli Latin okunuşu ayrı kaderde',kat,a[1][-15:]+'||'+b[1][:20]); break
    # 13 cümle sonu ❌ ile ✅ ortasında
    # çakışma için parçalar
    for d,t in B:
        t=t.strip()
        if len(t)>=40: cakisma[re.sub(r'\s+',' ',t)][d]+=1
print('öğe',n)
for h in sorted(H):
    print('\n%s  toplam=%d'%(h,sum(H[h].values())), dict(H[h]))
    for a,b in EX[h][:3]: print('   -',a,'|',b)
# 14 aynı parça çelişkili
c=[(t,v) for t,v in cakisma.items() if v['✅'] and v['❌']]
print('\nH14 aynı metin parçası bir yerde ✅ bir yerde ❌:',len(c))
for t,v in c[:4]: print('   -',dict(v),t[:120])
