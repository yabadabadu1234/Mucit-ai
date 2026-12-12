import json, re, html, pathlib, unicodedata
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
HERE = pathlib.Path(__file__).resolve().parent
KOKLER = Y.KELIME_KAYDI / 'kuranda_var' / 'kokler'
CIKTI = Y.KOK_MADDELERI
KELIME_SIRASI = ['Kamus', 'Vankulu', 'Kubbealtı Lügati', 'Luggat']

OKUNUS = ("Â, î ve û uzun ünlülerdir. Kelime içindeki kesme işareti (') hemze ya da ayn harfini gösterir. Kâf, sâd, dâd, tâ ve zâ harfleri kalın okunan harflerdir; Türkçe yazımda k, s, d, t ve z ile gösterilir. Parantez içindeki Arapça kelime, Türkçe okunuşunun hemen yanına yazılan aslıdır.")
TERIMLER = ("Bâtın: bir şeyin içi, görünmeyen yanıdır. Hayyiz: bir şeyin kapladığı ve içinde durduğu yerdir. Mevsuf: bir sıfatla nitelenen şeydir. Müteharrik: hareket eden şeydir. Itlâk: bir kelimeyi geniş bir mana için kullanmaktır. İstiâre: bir kelimeyi benzetme yoluyla asıl manasından başka bir mana için kullanmaktır. Mecâz: kelimeyi bir alâkayla asıl manasının dışında kullanmaktır; asıl manadaki kullanıma hakîkî denir. Kıyas: benzerliğe dayanarak bir hükmü başka şeye geçirmektir. Masdar: fiilin isim hâlidir. Şâz: kaideden ayrılan, alışılmışın dışında kalandır. İbdâl: bir harfin yerine başka bir harfin gelmesidir. Tasğîr: bir kelimeyi küçültme kalıbına sokmaktır.")

def kiril_temizle(s):
    s = s.replace('караlık','karalık').replace('пир-i','pîr-i').replace('ана ','ana ')
    return s.replace('ѻ','•').replace('і','i')

def temiz(s):
    s = kiril_temizle(s or '')
    s = re.sub(r'❌.*?❌', ' ', s, flags=re.S).replace('✅', '')
    s = re.sub(r'([A-Za-zâîûÂÎÛçğıöşüÇĞİÖŞÜ])([\u0600-\u06FF])', r'\1 \2', s)
    s = re.sub(r'([;,])(?=\S)', r'\1 ', s)
    return re.sub(r'[ \t]+', ' ', s).strip()

def nfd(s):
    return unicodedata.normalize('NFD', s)

def kok_json(kok):
    return json.load(open(KOKLER / (kok + '.json'), encoding='utf-8'))

def madde_metni(m):
    if 'manalar' in m:
        pr = [temiz(x.get('tanim', '')) for x in m['manalar']]
        return ' '.join(x if x[-1:] in '.;:!?' else x + ';' for x in pr if x)
    return temiz(m.get('metin', ''))

def lugat_paragrafi(d, kelime, eserler=None):
    parca, kaynak = [], []
    for eser in (eserler or KELIME_SIRASI):
        for m in (d.get('lugat') or {}).get(eser, []):
            if nfd(kelime) in [nfd(x) for x in (m.get('kelime') or [])]:
                t = madde_metni(m)
                if t:
                    parca.append('%s: %s' % (eser, t)); kaynak.append(eser)
    return ' '.join(parca), '; '.join(dict.fromkeys(kaynak))

def html_uret(d):
    o = ['<meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>%s</title>' % html.escape(d['baslik_suali']),
         '<body style="font:17px/1.6 Georgia;max-width:760px;margin:2em auto;padding:0 1em"><h1>%s</h1>' % html.escape(d['baslik_suali'])]
    for b in d['bloklar']:
        c = html.escape(b['cevap']).replace('Resim şudur:', '<i>Resim şudur:</i>')
        o.append('<h2>%s</h2><p style="white-space:pre-line">%s</p><small>%s</small>' % (html.escape(b['sual']), c, html.escape(b['kaynak'])))
    o.append('<h2>Bu sayfada geçen okunuş işaretleri nasıl okunur?</h2><p>%s</p>' % html.escape(OKUNUS))
    o.append('<h2>Bu sayfada geçen terimler ne demektir?</h2><p>%s</p>' % html.escape(TERIMLER))
    return ''.join(o)

def yaz(d):
    ad = d['kok']
    (CIKTI / (ad + '.json')).write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8')
    (CIKTI / (ad + '.html')).write_text(html_uret(d), encoding='utf-8')
    return len(d['bloklar'])
