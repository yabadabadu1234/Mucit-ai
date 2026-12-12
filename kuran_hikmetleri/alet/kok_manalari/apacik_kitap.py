import sys, re, json, html, collections, pathlib, time
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'turetme_motoru'))
import kok_kitabi as KK
import lugat_sayfa as LS
import mesmu as MS
from ehemmiyet_isaretle import ehemmiyetli
from agac_oku import oku as agac_oku
import morfo as MO_M
MO_H = MO_M.kok_isimleri_h()

E = html.escape
CIKTI = Y.APACIK_KITAP
ARAP = '؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿'
AR_PARCA = re.compile('[%s][%s‌‍ـ ]*[%s]|[%s]' % (ARAP, ARAP, ARAP, ARAP))
KUR = Y.KAYNAK / 'sure'
AGAC = agac_oku()
KAVRAM = json.load(open(Y.NESIR / 'KAVRAM_UZAYI.json', encoding='utf-8'))
SINIF = {'sâlim': 'sâlim (sağlam kök)', 'muzâ‘af': 'muzâ‘af (ikiz harfli kök)', 'misâl': 'misâl (ilk harfi illetli kök)', 'ecvef': 'ecvef (ortası illetli, içi oyuk kök)', 'nâkıs': 'nâkıs (sonu illetli, eksik kök)', 'mehmûz': 'mehmûz (hemzeli kök)'}
ESER_AD = {'Kubbealtı Lügati': 'Kubbealtı Sözlüğü'}
ESER_SIRA = ['Kubbealtı Lügati', 'Kamus', 'Vankulu', 'Luggat', 'Lugat-ı Remzi', 'Kamus-u Türki']
KAYNAK_ASIL = {}
for _kk, _g in KAVRAM['hiyerarsi'].items():
    for _ka, _L in _g.items():
        for _x in _L:
            for _a in _x['asillar']:
                KAYNAK_ASIL[_a] = _x['ad']


SEKME_CUBUGU = re.compile(r'(?:Kaynaklar|Sources)\s*;\s*(?:meta|üst)[^\n]{0,200}?;\s*(?=$|\n)')
KISALTMA = [(re.compile(r'\bkrş\.'), 'karşılaştırınız'), (re.compile(r'\bbkz\.'), 'bakınız'), (re.compile(r'\bvb\.'), 've benzeri'), (re.compile(r'\bvs\.'), 've saire')]


def metin_duzelt(t):
    t = t.replace('samp;', 'ṯ').replace('і', 'i').replace('ѕ', 'ṯ')
    t = SEKME_CUBUGU.sub(' ', t)
    t = re.sub(r'\s*\|\|\s*', ' ', t)
    t = re.sub(r'\(\s*\)|\[\s*\]|\{\s*\}', ' ', t)
    t = re.sub(r'\s*[\[(]\d{1,2}/\d{2,4}[\])]', '', t)
    t = re.sub(r'(?<![\d:])\b\d{1,2}/\d{3,4}\b', '', t)
    for rx, y in KISALTMA:
        t = rx.sub(y, t)
    t = re.sub(r'\b([Vv]e)(\s+[Vv]e\b)+', r'\1', t)
    return t


def meal_duzelt(t):
    t = re.sub(r'([.!?;:])(?=[A-ZÇĞİÖŞÜ])', r'\1 ', t)
    t = re.sub(r'(?<=[A-Za-zÇĞİÖŞÜçğıöşü’])\(', ' (', t)
    t = re.sub(r'\)(?=[A-Za-zÇĞİÖŞÜçğıöşü])', ') ', t)
    return re.sub(r' {2,}', ' ', t)


def ham(s):
    return re.sub(r'[ \t]+', ' ', metin_duzelt(html.unescape(s or ''))).strip()


def ar(s):
    return AR_PARCA.sub(lambda m: '<bdi class="ar">%s</bdi>' % m.group(0), E(s))


def anlam(k, fl):
    return KK.EM.LEX[k][1] if fl else KK.KA.get(k, '')


def _yukle(y):
    y = pathlib.Path(y)
    return json.load(open(y, encoding='utf-8')) if y.exists() else {}


KISA_DUZ = {k: v['duzeltme'] for k, v in _yukle(Y.KOK_ESAS / 'kisa_anlam_duzeltme.json').items() if v.get('duzeltme')}
_AD_IDX = {a: i for i, (a, f) in enumerate(KK.CESIT)}
import unicodedata
SINIF_DUZ = {unicodedata.normalize('NFD', k): _AD_IDX[v['sinif']] for k, v in _yukle(Y.KOK_ESAS / 'turev_sinif_duzeltme.json').items()}
EDAT_DUZ = {k: v['duzeltme'] for k, v in _yukle(Y.KOK_ESAS / 'edat_token_anlamlari.json').items() if v.get('duzeltme')}


def kisa_anlam(k, fl):
    return KISA_DUZ.get(k) or anlam(k, fl).split(' / ')[0]


_AYET = {}


def ayet_arapca(key):
    s, a = map(int, key.split(':'))
    if s not in _AYET:
        _AYET[s] = json.load(open(KUR / ('%d.json' % s), encoding='utf-8'))['verses']
    t = _AYET[s][a - 1]['arabic'].strip()
    return '﴿%s﴾' % t + ' ' + ''.join(chr(0x660 + int(c)) for c in str(a))


def kelimeler_satiri(key):
    s, a = map(int, key.split(':'))
    kw = KK.KEL.get(key, {})
    if kw and key in KK.DS:
        T, st = KK.tokenler(key)
        o = []
        j = 0
        for t in T:
            if KK.MD.isaret(t):
                continue
            j += 1
            for (k, fl) in kw.get(j, []):
                yeni = KK.ILKL.get((k, fl)) and KK.ILKL[(k, fl)][:3] == (s, a, j)
                t = re.sub(r'\s*﴿[^﴾]*﴾', '', t).strip()
                o.append('(%s) %s [%s]' % (t, EDAT_DUZ.get(t) or kisa_anlam(k, fl), 'yeni kök' if yeni else 'önceki kök'))
        if o:
            return '; '.join(o)
    return '; '.join('%s %s [%s]' % (x[0], kisa_anlam(x[0], x[1]), 'yeni kök' if x[2] else 'önceki kök') for x in KK.AK[key])


def sonraki(key):
    o = []
    for x in KK.YENI[key]:
        L = KK.sonraki_gecisler(x, key, 3)
        o.append('%s %s' % (x[0], ', '.join(L) if L else 'başka âyette geçmez'))
    return '; '.join(o)


def fiil_kisa(k):
    d = KK.kok_json(k) or {}
    return d.get('fiil') or d.get('anlam', '').split(':', 1)[-1].split(',')[0].split(' / ')[0].strip()


def sure_kutusu(s):
    r = KK.SU[s]
    ay = KK._AYS[s]
    yn = [x for key in KK.ORD if int(key.split(':')[0]) == s for x in KK.YENI[key]]
    en = [x for x, c in KK.SUREKOK[s].most_common(6)]
    bol = '; '.join('%d. %s (%d âyet)' % (i + 1, k[4], len(KK.KIS_AYET[id(k)])) for i, k in enumerate(KK.KI[s]))
    ad, arb = KK.SADI[s].split(' (')
    return ('<div class="sk"><b>%d. %s (%s)</b><div>Konu: %s · %d âyet · %d yeni kök</div><div>Yeni kökler: %s</div><div>Bölümleri: %s</div><div>En sık geçen kökler: %s</div></div>' % (
        s, E(ad), ar(arb.rstrip(')')), E(KK.KUME[s]), len(ay), len(yn),
        ', '.join('%s (%s)' % (ar(x[0]), E(fiil_kisa(x[0]))) for x in yn if not x[1]) or 'yok',
        E(bol), '; '.join('%s %s (%d âyet)' % (ar(x[0]), E(kisa_anlam(x[0], x[1])), KK.SUREKOK[s][x]) for x in en)))


def ayet_satiri(key):
    kok = ', '.join(ar(x[0]) for x in KK.AK[key])
    if KK.YENI[key]:
        return ('<div class="yk"><div class="yb">%s · %d Yeni Kök</div><div class="ay">%s</div><div><b>Kelimeler:</b> %s</div><div><b>Sonraki geçişleri:</b> %s</div></div>' % (
            key, len(KK.YENI[key]), ar(ayet_arapca(key)), ar(kelimeler_satiri(key)), ar(sonraki(key))))
    return '<div class="sat"><div class="kl"><b>Kökler:</b> %s</div><div class="ay"><b class="no">%s</b> %s</div></div>' % (kok, key, ar(ayet_arapca(key)))


def ayet_gruplari(s):
    anahtarlar = [k for k in KK.ORD if int(k.split(':')[0]) == s]
    gruplar = []
    for key in anahtarlar:
        if gruplar and KK.ME[key] == KK.ME[gruplar[-1][-1]]:
            gruplar[-1].append(key)
        else:
            gruplar.append([key])
    return ''.join('<div class="g">%s<div class="ml">%s</div></div>' % (''.join(ayet_satiri(k) for k in g), E(meal_duzelt(KK.ME[g[0]]))) for g in gruplar)


GUVENLI = {0, 3, 4}
SON_HAREKE = re.compile('[\u064b-\u0650\u0652]+$')
KOKLU = {'fâil': 3, 'mef‘ûl': 4, 'masdar': 0}


def govde(x):
    x = (x or '').replace('\u0640', '').replace('\u0670', 'ا')
    for a_, b_ in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ٱ', 'ا'), ('ى', 'ي')):
        x = x.replace(a_, b_)
    x = re.sub('[\u0610-\u061a\u06d6-\u06ed]', '', x)
    return SON_HAREKE.sub('', x)


def turev_satirlari(k):
    d = KK.kok_json(k)
    G = MS.mustak_tam(d) if d else {}
    G = sorted(G.items(), key=lambda kv: ('bâb' in kv[0] or 'Rubâ' in kv[0], list(G).index(kv[0])))
    motor = collections.defaultdict(list)
    lugat = []
    tum = []
    for g, L in G:
        for ci, (ad, f) in enumerate(KK.CESIT):
            if f(g):
                for row in L:
                    motor[KK.MF.iskelet(row[2])].append((ci, row[2], row[4]))
                    tum.append((ci, govde(row[2]), row[4]))
                    if row[5] == 'lugat':
                        lugat.append((ci, row[2], row[4]))
    kuran = []
    gor = set()
    for (lem, c), (n, ilk, yuzey, _pos) in MO_H.get(k, {}).items():
        bicim = yuzey.most_common(1)[0][0]
        gb = govde(bicim)
        tam = sorted({cj for cj, b, t in tum if b == gb})
        elle = SINIF_DUZ.get(unicodedata.normalize('NFD', '%s|%s' % (k, SON_HAREKE.sub('', bicim))))
        if elle is not None:
            ci = elle
        elif c:
            ci = KOKLU[c]
        elif len(tam) == 1:
            ci = tam[0]
        elif 'ADJ' in _pos:
            ci = next((x for x in (7, 5, 6) if x in tam), -1)
        else:
            ci = -1
        t = next((t for cj, b, t in tum if cj == ci and b == gb), '') if ci in GUVENLI and len(tam) == 1 else ''
        kuran.append((ci, SON_HAREKE.sub('', bicim), t, ilk))
        gor.add((ci, KK.MF.iskelet(lem)))
    ozel_ham = [x for x in lugat if (x[0], KK.MF.iskelet(x[1])) not in gor]
    sinif = collections.OrderedDict()
    for ci, f, tr in ozel_ham:
        sinif.setdefault((govde(f), tr), [f, set()])[1].add(ci)
    ozel = [(next(iter(c)) if len(c) == 1 else -1, f, tr) for (g, tr), (f, c) in sinif.items()]
    return sorted(kuran, key=lambda x: x[0]), sorted(ozel, key=lambda x: x[0])


def anlam_ailesi(k):
    a = KAVRAM['asillar']
    anah = [x for x in (k + '¹', k) if x in a]
    if not anah:
        return ''
    x = a[anah[0]]
    ad = KAYNAK_ASIL.get(x['asil']) or x['kavram']
    uye = []
    for kom in x.get('komsu', []):
        kk = re.sub('[¹²³⁴⁵⁶⁷⁸⁹]', '', kom)
        d = KK.kok_json(kk)
        s = (d or {}).get('fiil') or (d or {}).get('anlam', '').split(':', 1)[-1].split(',')[0].strip()
        uye.append('%s (%s)' % (ar(kk), E(s)))
    return '<div><b>Aynı anlam ailesi (%s):</b> %s</div>' % (E(ad), ', '.join(uye))


def lugat_metinleri(d):
    o = []
    b = collections.OrderedDict()
    gor = set()
    for eser, L in (d.get('lugat') or {}).items():
        for m in L:
            if 'manalar' in m:
                for mn in m['manalar']:
                    kk = ehemmiyetli(m.get('koken') or '').strip()
                    g = ((kk + ' — ') if kk else '') + ehemmiyetli(mn.get('tanim', '')).strip()
                    bas = m.get('madde', '') + ((' · ' + m['tur']) if m.get('tur') else '')
                    if g and g not in gor:
                        gor.add(g)
                        b.setdefault(eser, []).append((bas, g))
            elif m.get('metin') and ehemmiyetli(m['metin']) and ehemmiyetli(m['metin']) not in gor:
                gor.add(ehemmiyetli(m['metin']))
                b.setdefault(eser, []).append((m.get('madde', ''), ehemmiyetli(m['metin'])))
    for eser in ESER_SIRA + sorted(set(b) - set(ESER_SIRA)):
        if eser in b:
            o.append('<p><b class="et">%s:</b> %s</p>' % (E(ESER_AD.get(eser, eser)), ' '.join('<b>%s</b> — %s' % (ar(ham(bs)), ar(ham(g))) for bs, g in b[eser])))
    for m in d.get('mekayis') or []:
        o.append('<p><b class="et">Mekâyîs (İbn Fâris) · %s:</b> %s</p>' % (ar(ehemmiyetli(m.get('baslik_tr', ''))), ar(ham(ehemmiyetli(m.get('metin_tr', ''))))))
    cm = ehemmiyetli((d.get('cebel') or {}).get('mihveri_tr', ''))
    if cm:
        o.append('<p><b class="et">Cebel (Köken Sözlüğü):</b> %s</p>' % ar(ham(cm)))
    ea = d.get('etymarab') or {}
    if ea.get('kok_maddesi_tr') and not ea.get('bos') and not ea.get('yer_tutucu') and ehemmiyetli(ea['kok_maddesi_tr']):
        o.append('<p><b class="et">EtymArab (Oslo Üniversitesi):</b> %s</p>' % ar(ehemmiyetli(ea['kok_maddesi_tr'])))
    return ''.join(o)


def temel_anlam(k):
    L = AGAC.get(k) or []
    return ' '.join('%d. %s%s' % (i + 1, n['mana'], ''.join(' · ' + t['mana'] for t in n['turev'])) for i, n in enumerate(L))


def sayfa_metni(sayfa):
    return ''.join('<p><b class="et">%s</b></p><p>%s</p><p style="font-size:7.4pt;color:#6b7a99">%s</p>' % (ar(b['sual']), ar(b['cevap']), E(b['kaynak'])) for b in sayfa['bloklar'])


def kok_bolumu(no, k, fl):
    d = KK.kok_json(k) if not fl else None
    f = KK.KF.get(k if fl == 0 else k + '·', [0, 0])
    ilk = KK.ILKT[(k, fl)]
    if fl:
        return '<div class="kk"><div class="kb"><b>%d. %s — %s</b><div>İlk geçtiği âyet: %s · Kur’ân’da %d âyette, %d geçiş · lügat başlığı (kökü olmayan kelime)</div></div><p><b class="et">Anlamı:</b> %s</p></div>' % (
            no, ar(k), E(kisa_anlam(k, 1)), ilk, f[0], f[1], E('; '.join(KK.EM.LEX[k][2])))
    kur, ozel = turev_satirlari(k)
    kutu1 = ('<div class="tb"><b>Kur’ân’da geçen türevleri:</b> %s</div>' % '; '.join(
        '%s: %s' % (E(KK.CESIT_AD[c]), ', '.join((ar(a) + ((' ' + ar(tr)) if tr else '') + ' ' + E(i)) for cc, a, tr, i in kur if cc == c))
        for c in sorted({x[0] for x in kur}))) if kur else ''
    kutu2 = ('<div class="tb"><b>Özel sözlük anlamlı türevler:</b> %s</div>' % '; '.join(
        ((E(KK.CESIT_AD[c]) + ': ') if c != -1 else '') + ', '.join((ar(a) + ' (' + ar(tr) + ')') for cc, a, tr in ozel if cc == c)
        for c in sorted({x[0] for x in ozel}))) if ozel else ''
    sinif = SINIF.get((d or {}).get('sinif'), (d or {}).get('sinif', ''))
    bas = '<div class="kb"><b>%d. %s — %s</b><div>İlk geçtiği âyet: %s · Kur’ân’da %d âyette, %d geçiş%s · Sınıf: %s%s</div>%s</div>' % (
        no, ar(k), E(kisa_anlam(k, 0)), ilk, f[0], f[1], ' · yalnız bir âyette geçer' if f[0] == 1 else '', E(sinif), (' · Fiil kökü: %s' % E(d['fiil'])) if d and d.get('fiil') else '', anlam_ailesi(k))
    sayfa = _yukle(Y.KOK_MADDELERI / ('%s.json' % k))
    if sayfa.get('bloklar'):
        return '<div class="kk">%s%s</div>' % (bas, sayfa_metni(sayfa))
    return '<div class="kk">%s%s%s<p><b class="et">Kök anlamı:</b> %s</p><p><b class="et">Temel anlamı:</b> %s</p>%s</div>' % (
        bas, kutu1, kutu2, ar(anlam(k, 0)), ar(temel_anlam(k)), lugat_metinleri(d or {}))


def gramer_rehberi():
    sinif = [('sâlim', 'Selâmet (sağlam, kusursuz)', 'Üç harfinde de zayıf harf (vav, yâ), hemze veya ikiz harf bulunmayan "sağlam" kök (ör. ketebe).'),
             ('muzâ‘af', 'Da‘f (katlamak, ikiye katlamak)', 'İkinci ve üçüncü harfi aynı olan "ikiz harfli" kök (ör. secc, fekk). Şeddeli okunur.'),
             ('misâl', 'Misl (benzer)', 'İlk harfi vav veya yâ olan kök (ör. vehece). Geçmiş zamanı sağlam fiile "benzediği" için bu adı alır.'),
             ('ecvef', 'Cevf (boşluk, oyuk)', 'Ortadaki harfi vav veya yâ olan "içi oyuk" kök (ör. sevt, reyn). Ortadaki harf kolayca uzun ünlüye dönüşür.'),
             ('nâkıs', 'Naks (eksilmek)', 'Son harfi vav veya yâ olan "sonu eksik" kök (ör. deha, leza). Çekimde son harf sıkça düşer.'),
             ('mehmûz', 'Hemze (boğaz duraksaması)', 'Üç harfinden biri hemze olan kök (ör. kef‘e).')]
    t1 = ''.join('<tr><td><b>%s</b></td><td><i>%s</i></td><td>%s</td></tr>' % tuple(map(E, x)) for x in sinif)
    tur = [('masdar', 'Sadr (göğüs, çıkış kaynağı)', 'Eylemin çıplak adı: toplamak, yükselmek, alevlenmek. Bütün türevler buradan "çıkar".'),
           ('ism-i merre', 'Merre (bir defa, kez)', 'İşin tek bir sefer yapıldığını gösteren isim: bir kere toplama.'),
           ('ism-i hey’et', 'Hey’et (duruş, biçim)', 'İşin nasıl / hangi tarzda yapıldığını gösteren isim: toplama tarzı.'),
           ('ism-i fâil', 'Fiil (iş yapmak)', 'İşi yapan kişi veya şey: toplayan, yükselen.'),
           ('ism-i mef‘ûl', 'Fiil (işten etkilenmek)', 'İşten etkilenen, yapılan şey: toplanan, yakılan.'),
           ('sıfat-ı müşebbehe', 'Şebeh (benzemek)', 'Geçici değil, kalıcı özellik bildiren sıfat: her daim parlak, doğuştan yüce.'),
           ('mübalağa', 'Bülûğ (zirveye ulaşmak)', 'İşi çok fazla veya meslek edinerek yapan: çok parlak, çok akan.'),
           ('ism-i tafdîl', 'Fadl (fazlalık, üstünlük)', 'Karşılaştırma ve üstünlük: daha yüksek, en parlak.'),
           ('ism-i mekân/zaman', 'Mekân (yer) / Zaman (vakit)', 'İşin yapıldığı yer veya vakit: toplanma yeri, batma vakti.'),
           ('masdar-ı mîmî', 'Mim harfli kaynak', 'Başına "m" harfi alarak eylem adı yapan kalıp: toplama.'),
           ('ism-i âlet', 'Âlet (araç)', 'İşi yapmaya yarayan araç: toplama âleti, tartı.'),
           ('tasğîr', 'Sağîr (küçük)', 'Küçültme veya sevgi/azlık bildirir: azıcık toplama, kitapçık.'),
           ('ism-i mensûb', 'Neseb (soy, aidiyet)', 'Bir şeye ait olma eki (-sal / -sel / -li): toplama ile ilgili.'),
           ('masdar-ı sınâî', 'Sınâat (üretme, yapma)', 'Sonuna "-lık / -lik" getirerek soyut kavram üreten: insanlık, parlaklık.'),
           ('ism-i masdar', 'Kısa kaynak ismi', 'Masdardan birkaç harf eksilerek oluşan kısa eylem adı.'),
           ('ism-i cins', 'Cins (tür, soy)', 'Tek tek değil, bir şeyin tüm türünü anlatan ad.'),
           ('cem‘-i mükesser', 'Kesr (kırmak)', 'Sonuna ek almadan, kelimenin iç kalıbı kırılarak yapılan çoğul (kitap / kütüb gibi).'),
           ('cem‘u’l-cem‘', 'Çoğulun çoğulu', 'Zaten çoğul olan bir kelimenin bir daha çoğul yapılması (topluluklar).')]
    t2 = ''.join('<tr><td>%d</td><td><b>%s</b></td><td><i>%s</i></td><td>%s</td></tr>' % ((i + 1,) + tuple(map(E, x))) for i, x in enumerate(tur))
    modeller = [('sâlim', 'فعل'), ('muzâ‘af', 'فعع'), ('misâl', 'وعل'), ('ecvef', 'قول'), ('nâkıs', 'فعو'), ('mehmûz', 'فعء')]
    tablo = {}
    for ad, kok in modeller:
        gr = MS.motor_satirlari(kok)
        tablo[ad] = gr
    anahtar = [lambda g: g == 'masdar · sülâsî mücerred', lambda g: g.startswith('ism-i merre'), lambda g: g.startswith('ism-i hey'), lambda g: g.startswith('ism-i fâil') and 'sülâsî' in g,
               lambda g: g.startswith('ism-i mef') and 'sülâsî' in g, lambda g: g.startswith('sıfat-ı müşebbehe'), lambda g: g.startswith('mübalağa'), lambda g: g.startswith('tafdîl'),
               lambda g: g.startswith('mekân/zaman'), lambda g: g.startswith('masdar-ı mîmî'), lambda g: g.startswith('âlet'), lambda g: g.startswith('tasğîr'),
               lambda g: g.startswith('mensûb'), lambda g: g.startswith('masdar-ı sınâî'), lambda g: g.startswith('ism-i masdar'), lambda g: g.startswith('ism-i cins') and 'aday' not in g,
               lambda g: g.startswith('cem‘-i mükesser'), lambda g: g.startswith('cem‘u’l-cem‘')]
    satir = []
    for i, f in enumerate(anahtar):
        h = []
        for ad, kok in modeller:
            bulunan = []
            aday = False
            for g, rows in tablo[ad].items():
                if f(g):
                    for r in rows:
                        if r[2] not in bulunan:
                            bulunan.append(r[2])
                    if 'aday' in g:
                        aday = True
                    break
            h.append('<td>%s</td>' % (ar(' / '.join(bulunan[:2])) + (' (aday)' if aday else '') if bulunan else '✗'))
        satir.append('<tr><td>%d</td><td>%s</td>%s</tr>' % (i + 1, E(tur[i][0]), ''.join(h)))
    t3 = ''.join(satir)
    kume = collections.defaultdict(list)
    for s_, k_ in KK.KUME.items():
        kume[k_].append(s_)
    sirali = sorted(kume, key=lambda x: (x != 'Diğer', KK.tr_anahtar(x)))
    t4 = ''.join('<tr><td>%s</td><td>%s</td></tr>' % (E(k_), ', '.join(str(x) for x in sorted(kume[k_]))) for k_ in sirali)
    return ('<div class="kutu"><b>Bu Rehber Neden Var?</b> Eski sözlüklerde ve Arapça dilbilgisinde geçen terimler aslında çok basit bir mantığa dayanır. Aşağıdaki tabloları bir kez okuduğunuzda, kitap boyunca karşına çıkacak her terimi ezberlemeden mantığıyla anlayacaksın. Sözlük maddelerinde ayrıca şu 5 açık işaret kullanılır: «Örnek:» (Araplar şöyle kullanır) · (= aynı anlamda) · (kalıbında) · (1.–6. çekim) (fiilin altı temel ses kalıbından hangisi olduğu) · (aslen) (kelimenin ilk çıkış anlamı). Kelimenin harekesinde zaten görünen "fethasıyla, kesresiyle, zammıyla" gibi gereksiz tarifler temizlenmiştir.</div>'
            '<h3>1. Altı Kök Sınıfı (Üç Harfli Arapça Köklerin Mantığı)</h3><table class="t"><tr><th>Terim</th><th>Kelimenin Kökeni (Etimoloji)</th><th>Günlük Türkçe Mantığı</th></tr>%s</table>'
            '<h3>2. On Sekiz Türeme (Müştak) Kalıbının Kökeni ve Mantığı</h3><table class="t"><tr><th>#</th><th>Gramer Adı</th><th>Köken Anlamı</th><th>Türkçedeki Tam Karşılığı ve Mantığı</th></tr>%s</table>'
            '<h3>3. Altı Sınıflı Ortak Türeme Cetveli (Bütün Kökler İçin Tek Tablo)</h3><table class="t"><tr><th>#</th><th>Türeme Adı</th><th>Sâlim (F-A-L)</th><th>Muzâ‘af</th><th>Misâl</th><th>Ecvef</th><th>Nâkıs</th><th>Mehmûz</th></tr>%s</table>'
            '<h3>4. Mevzu Kümeleri (Aynı Konuyu İşleyen Sûreler)</h3><table class="t"><tr><th>Konu Başlığı</th><th>Bu Konudaki Sûre Numaraları</th></tr>%s</table>') % (t1, t2, t3, t4)


CSS = '''
@page{size:A4;margin:12mm 10mm 14mm 10mm;@top-left{content:string(baslik);font:8.5pt "DejaVu Sans",sans-serif;color:#6b7a99}@bottom-right{content:"Sayfa " counter(page) " / " counter(pages);font:8.5pt "DejaVu Sans",sans-serif;color:#6b7a99}}
@page:first{@top-left{content:""}}
@font-face{font-family:Amiri;src:url("file://%(y)s/Amiri-Regular.ttf");font-weight:400}@font-face{font-family:Amiri;src:url("file://%(y)s/Amiri-Bold.ttf");font-weight:700}
html{font:9.1pt/1.35 "DejaVu Sans",sans-serif;color:#222}body{margin:0}
.ar{font-family:Amiri,serif;font-size:1.22em;line-height:1.5}
.kapak{border:.3mm solid #1c355e;border-left:1.6mm solid #8a3a1c;padding:3mm 4mm;margin:0 0 3mm}.kapak b{font:700 16pt "DejaVu Serif",serif;color:#1c355e;display:block}.kapak div{font-size:9pt;color:#3a4766;margin-top:1.2mm}
h1.b{string-set:baslik content();font:700 13pt "DejaVu Serif",serif;color:#1c355e;border-bottom:.5mm solid #1c355e;margin:3mm 0 2mm;padding-bottom:1mm;break-after:avoid}
h3{font:700 9.6pt "DejaVu Sans",sans-serif;color:#9a4a22;margin:3mm 0 1.2mm;break-after:avoid}
.kutu{background:#fdf6df;border-left:1.2mm solid #8a3a1c;padding:2mm 3mm;margin:1.5mm 0;font-size:8.6pt}
table.t{border-collapse:collapse;width:100%%;font-size:8.4pt;margin:0 0 2mm}table.t th{background:#1c355e;color:#fff;text-align:left;padding:1.2mm 2mm}table.t td{border:.2mm solid #d0d6e2;padding:1mm 2mm;vertical-align:top}
.iki{column-count:2;column-gap:4mm;column-rule:.2mm solid #c6cde0}
.sk{background:#eaf0f8;border-left:1.2mm solid #1c355e;padding:1.6mm 2.4mm;margin:2mm 0;font-size:8.2pt}.sk b{color:#1c355e;font-size:9.4pt}
.a{border-bottom:.2mm solid #d0d6e2;padding:1.2mm 0}.a .no{font-size:9pt}.ay{font-family:Amiri,serif;font-size:11.6pt;line-height:1.7;direction:rtl;text-align:right;unicode-bidi:plaintext}.ay .ar{font-size:1em;line-height:1.7}.ay .no{direction:ltr;font-family:"DejaVu Sans";font-size:9pt}
.g{border-bottom:.2mm solid #d0d6e2;padding:1.2mm 0}.sat{display:flex;align-items:flex-start;gap:3mm;justify-content:space-between}.sat .kl{flex:0 0 38%%;text-align:left;padding-top:1mm}.sat .ay{flex:1}.ml{font-size:8.8pt;margin:.6mm 0 0}.kl{font-size:8.2pt;color:#27385e}
.yk{background:#fdf6df;border-left:1.2mm solid #8a3a1c;padding:1.6mm 2.4mm;margin:2mm 0;font-size:8.4pt}.yk .ay{padding-top:1.6mm}.yb{margin-bottom:1.2mm;font-weight:700;color:#9a4a22;font-size:9pt}
.kk{border-bottom:.3mm solid #1c355e;padding:1mm 0 2mm;margin:0 0 2mm}.kb{background:#eaf0f8;border:.2mm solid #c6cde0;border-left:1.2mm solid #1c355e;padding:1.6mm 2.4mm;margin:0 0 1.4mm;font-size:8.3pt}.kb b{font-size:9.6pt;color:#1c355e}
.tb{background:#f1f4fa;border:.2mm solid #c6cde0;padding:1.2mm 2mm;margin:0 0 1.2mm;font-size:8.2pt}
.kk p{margin:0 0 1.2mm;text-align:justify}.kk .ar,.tb .ar{font-size:1.08em;line-height:1.4}.et{color:#8a3a1c}
.dz{column-count:3;column-gap:3mm;column-rule:.2mm solid #c6cde0;font-size:8.2pt}.dz div{border-bottom:.15mm solid #d0d6e2;padding:.3mm 0}.dz b{font-weight:700}
''' % {'y': KK.YAZI}


def cilt_html(n, ad, grup):
    ss = sorted({g[0] for g in grup})
    ilk, son = ss[0], ss[-1]
    ayetler = [key for key in KK.ORD if int(key.split(':')[0]) in ss]
    yeni = [(x[0], x[1]) for key in ayetler for x in KK.YENI[key]]
    onceki = sorted({(x[0], x[1]) for key in ayetler for x in KK.AK[key] if not x[2]}, key=lambda x: KK.ar_anahtar(x[0]))
    baslik = 'Cilt %d · %s … %s — Apaçık Türkçe Baskı' % (n, KK.SLAT[ilk], KK.SLAT[son])
    o = ['<div class="kapak"><b>Cilt %d · %s … %s (Apaçık Türkçe Baskı)</b><div>%d Sûre (%d–%d) · %d Âyet · %d Yeni Kök · %d Önceki Kök</div><div>Hiçbir kısaltma, veritabanı numarası, orijinal sayfa kodu, İngilizce etimoloji veya anlaşılmaz sembol olmadan; baştaki Gramer Etimoloji ve Mantık Rehberi ile halktan herkesin ilk bakışta anlayacağı açık Türkçe baskı. (Meal: Hayrat Neşriyat)</div></div>' % (n, KK.SLAT[ilk], KK.SLAT[son], len(ss), ilk, son, len(ayetler), len(yeni), len(onceki))]
    o.append('<h1 class="b">Bölüm I · Gramer Terimleri Etimoloji ve Mantık Rehberi</h1>' + gramer_rehberi())
    o.append('<h1 class="b">Bölüm II · %d Sûre ve %d Âyet (%s %d – %s %d)</h1><div class="iki">' % (len(ss), len(ayetler), KK.SLAT[ilk], ilk, KK.SLAT[son], son))
    for s in ss:
        o.append(sure_kutusu(s))
        o.append(ayet_gruplari(s))
    o.append('</div>')
    o.append('<h1 class="b">Bölüm III · %d Yeni Kökün Sözlüğü (Sade ve Eksiksiz)</h1><div class="iki">' % len(yeni))
    for i, (k, fl) in enumerate(yeni):
        o.append(kok_bolumu(i + 1, k, fl))
    o.append('</div>')
    o.append('<h1 class="b">Bölüm IV · Merkezi Önceki Kökler Dizini (%d Kök)</h1><div class="dz">' % len(onceki))
    for k, fl in onceki:
        o.append('<div>%s · <b>%s</b></div>' % (ar(k), E(KK.ILKT[(k, fl)])))
    o.append('</div>')
    return '<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>%s</body></html>' % (E(baslik), CSS, ''.join(o))


def uret(secim):
    CIKTI.mkdir(exist_ok=True)
    plan = KK.planla()
    for n, ad, a, b, c in plan:
        if secim and n not in secim:
            continue
        t = time.time()
        H = CIKTI / ('cilt_%d.html' % n)
        H.write_text(cilt_html(n, ad, c), encoding='utf-8')
        KK.render_pdf(H, CIKTI / ('cilt_%d.pdf' % n))
        print('cilt', n, '%.0f sn' % (time.time() - t), flush=True)


if __name__ == '__main__':
    uret({int(x) for x in sys.argv[1].split(',')} if len(sys.argv) > 1 else None)
