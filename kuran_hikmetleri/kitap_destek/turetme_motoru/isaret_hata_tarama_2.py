import re,collections,random,sys
exec(open(__file__.replace('_2.py','_1.py')).read().split("H=collections")[0])
AR=re.compile('[؀-ۿ]'); LAT=re.compile('[A-Za-zÂâÎîÛûçğışöüÇĞİŞÖÜ]')
TR=re.compile(r'\b(ve|bir|bu|ile|olan|olur|ki|için|de|da|gibi|veya|denir|ise|ancak|yâ|her|şey|kimse|manâsına|ismidir|adıdır)\b')
C=collections.Counter(); EX=collections.defaultdict(list); random.seed(7)
def ek(h,kat,s):
    C[h]+=1
    EX[h].append((kat,s[:170].replace('\n',' ')))
for k,kat,m in ogeler():
    B=bloklar(m)
    for i,(d,t) in enumerate(B):
        ts=t.strip()
        if not ts: continue
        har=len(re.findall(r'[^\W\d_]',ts)); ar=len(AR.findall(ts))
        trk=len(TR.findall(ts.lower()))
        if d=='❌' and len(ts)>=60 and ar/(har or 1)<0.2 and trk>=5 and kat not in('mekayis metin_tr','cebel','etym temiz','etym kok_maddesi_tr') and not re.search(r'şöyle demiştir|Şârih|Mütercim|Muharrir|der ki|adıdır|ismidir|kabîle|ricâl',ts):
            ek('C ❌ içinde uzun düz Türkçe anlam cümlesi (özel isim/polemik belirtisi yok)',kat,ts)
        if d=='✅' and len(ts)>=70 and ar/(har or 1)>0.9 and kat.endswith(('tanim','metin')): ek('D ✅ içinde uzun saf Arapça yığın',kat,ts)
        if d=='✅' and i+1<len(B) and re.search(r'[\(\[“«]\s*$',t) : ek('E ✅ parçası açık parantez/tırnakla bitiyor (kapanışı ❌)',kat,t[-30:]+'|'+B[i+1][1][:30])
        if d=='✅' and i>0 and re.match(r'\s*[\)\]”»,;.:]',t) and B[i-1][0]=='❌': ek('F ✅ parçası kapanış işaretiyle başlıyor (açılışı ❌)',kat,B[i-1][1][-20:]+'|'+t[:25])
    ey=' '.join(t.strip() for d,t in B if d=='✅')
    for mm in re.finditer(r'\(\s*\)|\[\s*\]|,\s*,|;\s*;|\.\s*\.(?!\.)|\(\s*[,;.]|\s[,;]\s',ey):
        ek('G ✅ birleşiminde artık işaret',kat,ey[max(0,mm.start()-30):mm.end()+30]); break
    if kat.endswith('koken') and '✅' in m and kat.startswith(('Kamus','Vankulu')): ek('I Kamus/Vankulu kökeninde ✅ var',kat,m)
    if kat=='Kubbealtı Lügati koken' and '❌' in m: ek('J Kubbealtı kökeni (Ar.) ❌ içeriyor',kat,m)
for h in sorted(C):
    print('\n%s toplam=%d'%(h,C[h]), dict(collections.Counter(x[0] for x in EX[h])).__repr__()[:200])
    for a,b in random.sample(EX[h],min(5,len(EX[h]))): print('   -',a,'|',b)
