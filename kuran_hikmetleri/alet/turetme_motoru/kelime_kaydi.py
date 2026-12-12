import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import collections
import gzip
import json
import os
import re
import sys

import istikak as I
import mana_tasnif as MT
import awn_tasnif as AW
import muhassas as MH
import cebel as CB
import jeffery as JF
import etymarab as EA
import asas as AS
import kuran_korpusu as KQ
import prototip as PT
import turkce as T
import mekayis as MK
import osmanlica_lugat as OS
import wikt
import kok_sadelestir as KS

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
SOZ = os.path.join(Y.KAYNAK, 'sozluk')
ETI = os.path.join(Y.ETIMOLOJI_MADDELERI)
HAR = os.path.join(Y.VERI_HARICI)
CIKTI = os.path.join(Y.KELIME_KAYDI, 'KELIME_KAYDI.json.gz')

def okunur(o, g=0, en=110):
    ic = '  ' * (g + 1)
    dis = '  ' * g
    if isinstance(o, dict):
        if not o:
            return '{}'
        return '{\n' + ',\n'.join('%s%s: %s' % (ic, json.dumps(k, ensure_ascii=False), okunur(v, g + 1, en)) for k, v in o.items()) + '\n' + dis + '}'
    if isinstance(o, (list, tuple)):
        if not o:
            return '[]'
        if all(not isinstance(x, (dict, list, tuple)) for x in o):
            satir = '[' + ', '.join(json.dumps(x, ensure_ascii=False) for x in o) + ']'
            if len(satir) <= en:
                return satir
        return '[\n' + ',\n'.join(ic + okunur(x, g + 1, en) for x in o) + '\n' + dis + ']'
    return json.dumps(o, ensure_ascii=False)



def oku_json(p):
    return json.load(open(p, encoding='utf-8'))


def etimoloji():
    d = {}
    for f in os.listdir(ETI):
        if f.endswith('.md'):
            d[I.normala(f[:-3])] = open(os.path.join(ETI, f), encoding='utf-8').read()
    return d


import kaikki_suz as KS


HAM_KAIKKI = os.path.join(Y.KAYNAK, 'lugat', 'ham', 'kaikki_arabic.jsonl.xz')


def kaikki_yukle(yol, oncelik=(), siklik=None):
    """Kaikki dökümünü okur, her maddeye kökünü (e['k']) koyar. Kök kutusu olmayan fiil
    çekimlerinin kökü KS.kalip_koku ile asıl fiilden veya bâbın vezninden bulunur; bu yolla
    tek köke indirilemeyenlerin sıraları ikinci değer olarak döner (vikisozluk 'bag': kalıp belirsiz).
    oncelik: Kur'ân kökleri ile lügatlerin kök kümeleri; siklik: kökün Kur'ân'daki geçiş sayısı."""
    yol = yol or HAM_KAIKKI
    assert os.path.exists(yol), 'ham Kaikki dökümü yok: %s' % yol
    import lzma
    liste = []
    kalip = {}
    tablo = collections.defaultdict(set)
    asil = collections.defaultdict(set)
    for ln in (lzma.open(yol, 'rt', encoding='utf-8') if yol.endswith('.xz') else open(yol, encoding='utf-8')):
        d = json.loads(ln)
        e = KS.siki(d)
        k = KS.kok_bul(d)
        if k:
            e['k'] = k
            if d['pos'] == 'verb':
                r = I.normala(k.replace(' ', ''))
                for b in KS.tablo_bicimleri(d):
                    tablo[b, KS.harfle(d['word'])].add(r)
                for b in [d['word'], KS.harfle(d['word'])] + [f['form'] for f in d.get('forms', []) or [] if 'canonical' in (f.get('tags') or [])]:
                    asil[b].add(r)
        else:
            b = KS.kalip_bilgisi(d)
            if b:
                kalip[len(liste)] = b + (KS.cekim_bicimleri(d),)
        liste.append(e)
    yuzey = collections.defaultdict(set)
    for i, b in kalip.items():
        yuzey[b[:2]].add(KS.harfle(liste[i]['w']))
    oncelik = list(oncelik)
    oncelik[1:1] = [{I.normala(e['k'].replace(' ', '')) for e in liste if e.get('k')}]
    belirsiz = {}
    kardes = collections.defaultdict(collections.Counter)
    for i, (fiil, bab, unlu, cekimler) in kalip.items():
        e = liste[i]
        cekim_kok = set().union(set(), *[tablo.get((c, KS.harfle(fiil)), set()) for c in cekimler])
        k, nasil, adaylar = KS.kalip_koku(fiil, bab, unlu, e.get('fo') or [], cekim_kok, asil, yuzey[(fiil, bab)], oncelik, siklik or {})
        if k:
            e['k'] = k
            if nasil == 'kalıp: belirsiz':
                belirsiz[i] = adaylar
            else:
                kardes[fiil, bab][k] += 1
    for i, adaylar in belirsiz.items():
        liste[i]['k'] = KS.belirsiz_sec(adaylar, kardes[kalip[i][:2]], siklik or {})
    return liste, set(belirsiz)


KISA_HAREKE = re.compile('[\u064b-\u0650\u0652\u0670]')


def sade_ad(x):
    return KISA_HAREKE.sub('', re.sub(r'\d+$', '', x.strip())).replace('\u0640', '')


def kaikki_kok(e):
    k = e.get('k')
    return I.normala(k.replace(' ', '')) if k else None


def morfoloji():
    m = collections.defaultdict(list)
    for ln in open(os.path.join(HAR, 'eyupipler', 'quran-morphology.txt'), encoding='utf-8'):
        p = ln.rstrip('\n').split('\t')
        if len(p) < 4 or ':' not in p[0]:
            continue
        r = re.search(r'ROOT:([^|]+)', p[3])
        if r:
            m[I.normala(r.group(1))].append(p[0])
    return m


def uret():
    kel = oku_json(os.path.join(SOZ, 'kelimeler.json'))
    yuzey = oku_json(os.path.join(SOZ, 'yuzey_karsilik_bagi.json'))
    lemtr = {x['lem']: x for x in oku_json(os.path.join(SOZ, 'lemma_karsilik_uretim.json'))}
    kokdb = T.db()
    eti = etimoloji()
    wk = wikt.yukle()
    wtr = oku_json(os.path.join(HAR, 'eyupipler', 'word-translations-tr.json'))
    trw = oku_json(os.path.join(Y.TURETME_MOTORU, 'veri', 'tr_vikisozluk.json'))
    morf = morfoloji()
    osm = OS.yukle_onbellek()
    osm_kok = collections.defaultdict(dict)
    for anahtar, v in osm.items():
        kk, ll = anahtar.split('|', 1)
        osm_kok[kk][ll] = v
    kuran_kokleri = {I.normala(k['kok']) for k in kel if k['kok']} | set(kokdb)
    mk = MK.yukle()
    cb = CB.yukle()
    kk, kk_belirsiz = kaikki_yukle(sys.argv[1] if len(sys.argv) > 1 else '',
                                   [kuran_kokleri, set(mk), set(cb) | set(EA.yukle()) | set(AS.yukle())],
                                   {k_: len(v_) for k_, v_ in morf.items()})
    kk_kokleri = {kaikki_kok(e) for e in kk if e.get('k')}
    kq = KQ.yukle()
    lem_kok = {}
    for x in kel:
        if x['kok'] and x.get('lem'):
            lem_kok.setdefault(JF.sade(x['lem']), I.normala(x['kok']))
    kq_hedef = {}
    for k_, v_ in kq.items():
        if k_ in kuran_kokleri:
            kq_hedef[k_] = k_
        else:
            h_ = next((lem_kok[JF.sade(l_)] for l_ in v_['lemmalar'] if JF.sade(l_) in lem_kok), None)
            kq_hedef[k_] = h_ or k_
    kq_yeni = {h_ for h_ in kq_hedef.values() if h_ not in kuran_kokleri}
    kokler_ad = sorted(kuran_kokleri | set(mk) | kk_kokleri | set(EA.yukle()) | set(CB.yukle()) | set(AS.yukle()) | kq_yeni)
    kk_atama = [kaikki_kok(e) for e in kk]
    kk_yol = [('kalıp belirsiz' if i in kk_belirsiz else 'kök') if a else '' for i, a in enumerate(kk_atama)]
    lemma_kok = {}
    for e, a in zip(kk, kk_atama):
        if a:
            lemma_kok.setdefault(sade_ad(e['w']), a)
    for i, e in enumerate(kk):
        if not kk_atama[i] and e.get('fo'):
            for f in e['fo']:
                a = lemma_kok.get(sade_ad(f))
                if a:
                    kk_atama[i] = a
                    kk_yol[i] = 'asıl madde'
                    break
    mustak_kok = {}
    kaliplar, kidx = [], {}
    kokler = {}
    hata = collections.Counter()
    for k in kokler_ad:
        try:
            sinif, satir, red = I.tablo(k)
            bil, say = T.isle(k, satir)
            wikt.isle(k, satir)
        except Exception as e:
            hata[type(e).__name__] += 1
            kokler[k] = {'kok': k, 'durum': 'motor reddetti: %s' % type(e).__name__}
            continue
        gruplar = collections.OrderedDict()
        for s in satir:
            mustak_kok.setdefault(sade_ad(s['ar']), k)
            key = (s['grup'], s['ad'], s['etiket'], s['bab'])
            if key not in kidx:
                kidx[key] = len(kaliplar)
                kaliplar.append(list(key))
            gruplar.setdefault(s['grup'], []).append([kidx[key], s['ar'], s['lat'], s.get('tr', ''), s.get('guven', ''), s.get('tanik', '')])
        wl = wk.get(k, [])
        soz = {}
        x = kokdb.get(k)
        if x:
            soz['kok_anlamlari'] = x
        if k in eti:
            soz['etimoloji'] = eti[k]
        if k in osm_kok:
            soz['osmanlica_lugatler'] = {ll: {'sorgular': v['sorgular'], 'maddeler': v['maddeler']} for ll, v in osm_kok[k].items()}
        if k in mk:
            soz['mekayis'] = mk[k]
        if k in cb:
            soz['cebel_mihveri'] = cb[k]
        rm = wtr.get('rootMeanings', {}).get(k)
        if rm:
            soz['eyupipler_kok_anlami'] = rm
        kokler[k] = {'kok': k, 'sinif': sinif, 'turkce_fiil': ({'sap': bil['stem'], 'kaynak': bil['kaynak'], 'guven': bil['guven']} if bil else None),
                     'mustaklar': gruplar, 'reddedilen': [list(r) for r in red], 'sozlukler': soz,
                     'kuran_gecisleri': len(morf.get(k, [])), 'kuranda_var': k in kuran_kokleri}
    for i, e in enumerate(kk):
        if not kk_atama[i]:
            a = mustak_kok.get(sade_ad(e['w']))
            if a:
                kk_atama[i] = a
                kk_yol[i] = 'müştak'
    kelimeler = []
    for k in kel:
        y = yuzey.get(k['kelime'], {})
        l = lemtr.get(k['lem'], {})
        e = {'kelime': k['kelime'], 'kok': I.normala(k['kok']) if k['kok'] else '', 'lemma': k['lem'], 'tur': k['tur'], 'bab': k['bab'],
             'zaman': k['zaman'], 'ilk_gecis': k['ilk'], 'adet': k['adet'],
             'turkce': {'yuzey': y.get('tr', ''), 'lemma': l.get('tr', ''), 'lemma_durum': l.get('durum', ''),
                        'eyupipler': wtr.get('translations', {}).get(k['lem'], '')}}
        for ek in ('kok_durumu', 'asil'):
            if k.get(ek):
                e[ek] = k[ek]
        kelimeler.append(e)
    kq_ks = collections.defaultdict(collections.Counter)
    for (l_, pos_), n_ in KQ.koksuz_lemmalar().items():
        kq_ks[JF.sade(l_)][pos_] += n_
    for e in kelimeler:
        if not e['kok'] and e['lemma'] and JF.sade(e['lemma']) in kq_ks:
            e['korpus_turu'] = kq_ks[JF.sade(e['lemma'])].most_common(1)[0][0]
    jf = JF.yukle()
    jf_kullanildi = set()
    for e in kelimeler:
        a_ = JF.sade(e['lemma']) if e['lemma'] else ''
        if a_ in jf and a_ not in jf_kullanildi:
            e['jeffery'] = jf[a_]
            jf_kullanildi.add(a_)
    jf_eslesmeyen = [v for a_, v in jf.items() if a_ not in jf_kullanildi]
    kk_kok = collections.defaultdict(list)
    kk_koksuz = []
    kelime_dosyalari = {}

    def kd_ad(u):
        return re.sub(r'[^\w]+', '_', u, flags=re.U).strip('_')[:80] or 'adsiz'

    def kd_ekle(u, kaynak, kayit):
        d_ = kelime_dosyalari.setdefault(kd_ad(u), {'kelime': u, 'sozlukler': collections.OrderedDict()})
        d_['sozlukler'].setdefault(kaynak, []).append(kayit)
    for v in jf_eslesmeyen:
        kd_ekle(v['arapca'], 'jeffery', v)
    for i, e in enumerate(kk):
        e['yol'] = kk_yol[i]
        if kk_atama[i]:
            kk_kok[kk_atama[i]].append(e)
        else:
            kk_koksuz.append(e)
            kd_ekle(e['u'], 'kaikki_vikisozluk', e)
    ea = EA.yukle()
    kq_kok = {}
    for k_, v_ in kq.items():
        kq_kok.setdefault(kq_hedef[k_], []).append(v_)
    for k, r in kokler.items():
        if k in kq_kok:
            r.setdefault('sozlukler', {})['kuran_korpusu'] = kq_kok[k][0] if len(kq_kok[k]) == 1 else kq_kok[k]
        if k in ea:
            r.setdefault('sozlukler', {})['etymarab'] = ea[k]
        if k in kk_kok:
            r.setdefault('sozlukler', {})['kaikki_vikisozluk'] = kk_kok[k]
    kel_kok = {sade_ad(x['kelime']): I.normala(x['kok']) for x in kel if x['kok']}
    kel_kok.update({sade_ad(x['lem']): I.normala(x['kok']) for x in kel if x['kok'] and x.get('lem')})

    def kok_bul_kelime(ar):
        a = sade_ad(ar)
        if a in kel_kok:
            return kel_kok[a]
        if a in mustak_kok:
            return mustak_kok[a]
        if a.startswith('ال') and a[2:] in mustak_kok:
            return mustak_kok[a[2:]]
        return None

    renk = oku_json(os.path.join(SOZ, 'renk_sozluk.json'))
    renk_yer = collections.Counter()
    for ar, tr in renk.items():
        k = kok_bul_kelime(ar)
        if k and k in kokler:
            kokler[k].setdefault('sozlukler', {}).setdefault('renk_sozluk', {})[ar] = tr
            renk_yer['kök'] += 1
        else:
            kd_ekle(sade_ad(ar), 'renk_sozluk', {'kelime': ar, 'turkce': tr})
            renk_yer['kelime'] += 1

    import csv
    ont_yol = os.path.join(Y.KAYNAK, 'Concepts.csv')
    ont_iliski = os.path.join(Y.KAYNAK, 'Relations.csv')
    ont = {}
    for ln in csv.DictReader(open(ont_yol, encoding='utf-8')):
        ont[ln['conceptId']] = ln
    ust = collections.defaultdict(list)
    for ln in csv.DictReader(open(ont_iliski, encoding='utf-8')):
        for alan, ad in (('subTypeOfID', 'alt_tur_of'), ('partOfID', 'parca_of'), ('instanceOfID', 'ornek_of')):
            v = ln[alan]
            if v and v != 'NULL':
                ust[ln['concept_id']].append([ad, v])
    ont_yer = collections.Counter()
    ont_kunye = 'Arabic Ontology, Birzeit University (SinaLab, Mustafa Jarrar), ücretsiz sürüm, çıkarım 09-06-2024; atıf: Jarrar 2021 Applied Ontology 16:1; Jarrar ve Amayreh 2019 NLDB'
    for cid, c in ont.items():
        kayit = {'id': cid, 'arapca': [x.strip() for x in c['arabicSynset'].split('|') if x.strip()],
                 'ingilizce': [x.strip() for x in c['englishSynset'].split('|') if x.strip() and x.strip() != 'NULL'],
                 'tanim': c['gloss'], 'misal': (c['example'] if c['example'] != 'NULL' else ''), 'veri_kaynagi': c['dataSourceId'],
                 'ust': [[ad, v, (ont[v]['englishSynset'] if v in ont and ont[v]['englishSynset'] != 'NULL' else (ont[v]['arabicSynset'] if v in ont else ''))] for ad, v in ust.get(cid, [])],
                 'kunye': ont_kunye}
        yerler = set()
        for ar in kayit['arapca']:
            k = kok_bul_kelime(ar)
            if k and k in kokler:
                yerler.add(('k', k))
            else:
                yerler.add(('w', sade_ad(ar)))
        if not yerler:
            yerler.add(('w', 'concept_' + cid))
        for t, y in yerler:
            if t == 'k':
                kokler[y].setdefault('sozlukler', {}).setdefault('arabic_ontology', []).append(kayit)
                ont_yer['kök'] += 1
            else:
                kd_ekle(y, 'arabic_ontology', kayit)
                ont_yer['kelime'] += 1

    pilot = os.path.join(Y.KAYNAK, 'lugat', 'pilot')
    pilot_say = 0
    for alt, ad in (('kategori', 'kategori.json'), ('lean', 'صبر.json'), ('sema', 'صبر.json')):
        yol = os.path.join(pilot, alt, ad)
        if os.path.exists(yol) and 'صبر' in kokler:
            kokler['صبر'].setdefault('sozlukler', {}).setdefault('pilot', {})[alt] = oku_json(yol)
            pilot_say += 1
    yol = os.path.join(pilot, 'صبر.json')
    if os.path.exists(yol) and 'صبر' in kokler:
        kokler['صبر'].setdefault('sozlukler', {}).setdefault('pilot', {})['cebir'] = oku_json(yol)
        pilot_say += 1
    sayi = {'kelime': len(kelimeler), 'kok': len(kokler), 'kalip': len(kaliplar),
            'mustak_satiri': sum(len(v) for r in kokler.values() for v in r.get('mustaklar', {}).values()),
            'etimolojili_kok': sum(1 for r in kokler.values() if 'etimoloji' in r.get('sozlukler', {})),
            'kaikkili_kok': sum(1 for r in kokler.values() if 'kaikki_vikisozluk' in r.get('sozlukler', {})),
            'osmanlica_lugatli_kok': sum(1 for r in kokler.values() if any(v['maddeler'] for v in r.get('sozlukler', {}).get('osmanlica_lugatler', {}).values())),
            'osmanlica_madde': sum(len(v['maddeler']) for r in kokler.values() for v in r.get('sozlukler', {}).get('osmanlica_lugatler', {}).values()),
            'mekayisli_kok': sum(1 for r in kokler.values() if 'mekayis' in r.get('sozlukler', {})),
            'kuranda_yok_kok': sum(1 for r in kokler.values() if not r.get('kuranda_var', True)),
            'korpus_kok': len(kq), 'korpus_gecis': sum(v_['gecis'] for v_ in kq.values()), 'korpus_yeni_kok': len(kq_yeni), 'jeffery_girdi': len(jf), 'jeffery_eslesmeyen': len(jf_eslesmeyen), 'etymarab_kok': len(ea), 'cebel_mihverili_kok': sum(1 for r in kokler.values() if 'cebel_mihveri' in r.get('sozlukler', {})),
            'kok_anlamli_kok': sum(1 for r in kokler.values() if 'kok_anlamlari' in r.get('sozlukler', {})),
            'kaikki_girdi': len(kk), 'kaikki_koke_yerlesen': sum(len(v) for v in kk_kok.values()), 'kaikki_koksuz': len(kk_koksuz),
            'kaikki_yeni_kok': len(kk_kokleri - kuran_kokleri - set(mk)),
            'kaikki_kok_yolu': dict(collections.Counter(kk_yol)),
            'renk_sozluk_girdi': len(renk), 'renk_sozluk_yer': dict(renk_yer), 'ontoloji_kavram': len(ont), 'ontoloji_yer': dict(ont_yer), 'pilot_dosya': pilot_say,
            'motorun_reddettigi_kok': sum(hata.values()), 'kokü_olmayan_kelime': sum(1 for e in kelimeler if not e['kok'])}
    assert sayi['renk_sozluk_girdi'] == sum(renk_yer.values()), 'renk sözlüğü maddesi yerleşmedi'
    assert sayi['kaikki_girdi'] == sayi['kaikki_koke_yerlesen'] + sayi['kaikki_koksuz'], 'kaikki maddesi yerleşmedi'
    return {'sayilar': sayi, 'kaliplar': kaliplar, 'kokler': kokler, 'kelimeler': kelimeler, 'kaikki_koksuz': kk_koksuz, 'kelime_dosyalari': kelime_dosyalari}


MAHREC = {'halkiyye': 'ءهعحغخ', 'lehaviyye': 'قك', 'şeceriyye': 'جشض', 'esaliyye': 'صسز', 'nit‘iyye': 'طدت', 'lessiyye': 'ظذث', 'zelakiyye': 'رلن', 'şefeviyye': 'فبم', 'cevfiyye': 'ويا'}
BOLGE = {'halk': ('halkiyye',), 'dil': ('lehaviyye', 'şeceriyye', 'esaliyye', 'nit‘iyye', 'lessiyye', 'zelakiyye'), 'dudak ve cevf': ('şefeviyye', 'cevfiyye')}


def muhassas_agaci(mh):
    ag = {}
    for k, x in mh.items():
        t = ag.setdefault(x['kitap'], {'kok': 0, 'bab': {}})
        t['kok'] += 1
        b = t['bab'].setdefault(x['bab'] or '(bab başlığı yok)', [])
        b.append(k)
    return {'kaynak': 'İbn Sîde, el-Muhassas (Şâmile HTML; arşiv: archive.org/details/2564Htm); kök, kitabın kelimeleriyle kök dosyalarındaki biçimler eşlenerek bulundu, zenginleşme oranı en yüksek kitap seçildi', 'kok': len(mh), 'agac': ag}


def awn_agaci(aw):
    ag = {}
    for k, x in aw.items():
        u = ag.setdefault(x['ust'], {'kok': 0, 'orta': {}})
        u['kok'] += 1
        o = u['orta'].setdefault(x['orta'], {'kok': 0, 'ince': {}})
        o['kok'] += 1
        i = o['ince'].setdefault(x['ince'], {'kok': 0, 'dayanak_tanim': x['dayanak_tanim'], 'kokler': []})
        i['kok'] += 1
        i['kokler'].append(k)
    return {'yontem': 'Arabic WordNet v2; AWN kaydı olmayan köklerde İngilizce karşılık → WordNet (her kökte yontem alanı yazılı)', 'derinlik': 'Princeton WordNet üst-ata zincirinde 3. basamak (ince) → sözlük dosyası (orta, 44) → on ana bölüm (ust)', 'kok': len(aw), 'agac': ag}


def mana_agaci(mt):
    ag = {}
    ihlal = 0
    gor = {}
    for k, x in mt.items():
        u, o, i = x['ust'], x['orta'], x['ince']
        un = ag.setdefault(str(u['kume']), {'merkez_kok': u['merkez_kok'], 'merkez_mana': u['merkez_mana'], 'kok': 0, 'orta': {}})
        un['kok'] += 1
        on = un['orta'].setdefault(str(o['kume']), {'merkez_kok': o['merkez_kok'], 'merkez_mana': o['merkez_mana'], 'kok': 0, 'ince': {}})
        on['kok'] += 1
        inn = on['ince'].setdefault(str(i['kume']), {'merkez_kok': i['merkez_kok'], 'merkez_mana': i['merkez_mana'], 'kok': 0})
        inn['kok'] += 1
        ust_ata = gor.setdefault(('o', o['kume']), u['kume'])
        ihlal += ust_ata != u['kume']
        ihlal += gor.setdefault(('i', i['kume']), o['kume']) != o['kume']
    return {'yontem': 'çok dilli gömme (' + MT.MODEL + ') + Ward kümeleme; kök başına Türkçe/İngilizce/Arapça mana metinleri (kök anlamı, Vikisözlük, Arabic Ontology, Cebel, Mekâyîs) ayrı gömülüp ortalanır',
            'kesimler': list(MT.KESIMLER), 'ic_ice_olmayan_kok_sayisi': ihlal, 'kok': len(mt), 'agac': ag}


def tasnif_ozeti(agac):
    def say(x):
        return sum(say(v) for v in x.values()) if isinstance(x, dict) else len(x)
    d = {}
    for b, ms in sorted(agac.items()):
        d[b] = {'kok': say(ms), 'mahrec_sayisi': len(ms), 'mahrec': {}}
        for m, hs in sorted(ms.items()):
            d[b]['mahrec'][m] = {'kok': say(hs), 'harf_sayisi': len(hs), 'harf': {h: {'kok': say(fs), 'fasil_sayisi': len(fs), 'fasil': {f: len(v) for f, v in sorted(fs.items())}} for h, fs in sorted(hs.items())}}
    return {'seviyeler': 'bölge → mahreç → harf → fasıl (ilk iki illetsiz harf) → kök → kelime', 'kok': say(agac), 'bolge': len(agac),
            'mahrec': sum(len(v) for v in agac.values()), 'harf': sum(len(h) for v in agac.values() for h in v.values()),
            'fasil': sum(len(f) for v in agac.values() for h in v.values() for f in h.values()), 'agac': d}


def tasnif(kok):
    k = I.normala(kok)
    ilk = k[0]
    mahrec = next((m for m, h in MAHREC.items() if ilk in h), 'diğer')
    bolge = next((b for b, ms in BOLGE.items() if mahrec in ms), 'diğer')
    sade = ''.join(c for c in k if c not in 'ويا' + 'ء') or k
    fasil = (sade + sade[-1:])[:2]
    return {'fasil': fasil, 'harf': ilk, 'mahrec': mahrec, 'bolge': bolge}


def yaz():
    d = uret()
    taban = os.path.join(Y.KELIME_KAYDI)
    import shutil
    for eski in ('kokler', 'kelimeler', 'koksuz.json', 'FIHRIST.json', 'kuranda_var', 'kuranda_yok'):
        yol = os.path.join(taban, eski)
        if os.path.isdir(yol):
            shutil.rmtree(yol)
        elif os.path.exists(yol):
            os.remove(yol)
    gruplar = collections.defaultdict(list)
    koksuz = []
    for e in d['kelimeler']:
        (gruplar[e['kok']] if e['kok'] else koksuz).append(e)
    fih = {'kuranda_var': [], 'kuranda_yok': []}
    mt = MT.sinifla(d['kokler'])
    aw = AW.sinifla(d['kokler'], 3)
    aw.update(AW.ingilizce_sinifla(d['kokler'], aw, 3))
    mh = MH.sinifla(d['kokler'])
    cb_ = CB.yukle()
    as_ = AS.yukle()
    pt = PT.sinifla(d['kokler'], cb_, as_)
    kv = AW.kavramlar(d['kokler'], 4)
    from nltk.corpus import wordnet as WN_
    col = [c for c in AW.kolekzifikasyon(kv, 4, 150) if WN_.synset(c[0]).lexname() != WN_.synset(c[1]).lexname()][:3000]
    cbag = {}
    for k_, x_ in cb_.items():
        if k_ in d['kokler']:
            cbag.setdefault(x_['fasil'], []).append(k_)
    esas, ek_lugat, etim = KS.ekler()
    KS.tohum()
    agac = {}
    kelime_kok = {}
    toplam = collections.Counter()
    for k, r in d['kokler'].items():
        ad = 'kuranda_var' if r.get('kuranda_var') else 'kuranda_yok'
        klasor = os.path.join(taban, ad, 'kokler')
        os.makedirs(klasor, exist_ok=True)
        dugum = dict(r)
        dugum['tasnif'] = tasnif(k)
        dugum['mana_tasnif'] = aw.get(k) or {'durum': 'Arabic WordNet v2 kaydı yok'}
        dugum['ses_mana_tasnif'] = ({'kaynak': 'Cebel, el-Mu\'cemü\'l-İştikâkıyyü\'l-Mü\'asssal', 'fasil': cb_[k]['fasil'], 'mihveri': cb_[k]['mihveri'], 'sesler': cb_[k]['sesler'], 'fasil_ozeti': cb_[k]['fasil_ozeti'], 'tam_metin': cb_[k]['tam_metin']} if k in cb_ else {'durum': 'Cebel mu\'cemlerinde kök yok'})
        dugum['hakikat_mecaz_tasnif'] = ({'kaynak': AS.KAYNAK, 'hakikat': as_[k]['hakikat'], 'mecaz': as_[k]['mecaz'], 'kinaye': as_[k]['kinaye'], 'mecaz_var': as_[k]['mecaz_var']} if k in as_ else {'durum': "Esâsü'l-Belâğa'da madde yok"})
        dugum['prototip_yayilim_tasnif'] = pt.get(k) or {'durum': 'prototip veya mecaz kolu yok'}
        dugum['kolekzifikasyon_kavramlari'] = kv.get(k, [])
        dugum['muhassas_tasnif'] = mh.get(k) or {'durum': 'el-Muhassas metninde yeterince geçmiyor'}
        dugum['mana_tasnif_gomme'] = mt.get(k) or {'durum': 'tasnif edilemedi (köke ait mana metni yok)'}
        used = sorted({x[0] for v in r.get('mustaklar', {}).values() for x in v})
        dugum['kaliplar'] = {str(i): d['kaliplar'][i] for i in used}
        dugum['kelimeler'] = gruplar.get(k, [])
        yol = os.path.join(klasor, k + '.json')
        if os.path.exists(yol) and not os.environ.get('KOK_ZORLA'):
            raise SystemExit('Kök dosyaları elle düzeltilmiş, işaretlenmiş ve yerleştirilmiştir; bu üretici onları ham kaynaktan yeniden yazıp bozar. Durduruldu: %s (bilerek yazmak için KOK_ZORLA=1)' % yol)
        with open(yol, 'w', encoding='utf-8') as f:
            f.write(KS.okunur(KS.donustur(dugum, esas, ek_lugat, etim)) + '\n')
        toplam[ad] += os.path.getsize(yol)
        fih[ad].append([k + '.json', k, len(dugum['kelimeler']), sum(len(v) for v in r.get('mustaklar', {}).values())])
        t = dugum['tasnif']
        agac.setdefault(t['bolge'], {}).setdefault(t['mahrec'], {}).setdefault(t['harf'], {}).setdefault(t['fasil'], []).append(k)
        for e in dugum['kelimeler']:
            kelime_kok[e['kelime']] = k
    with open(os.path.join(taban, 'kuranda_var', 'koksuz.json'), 'w', encoding='utf-8') as f:
        f.write(okunur({'aciklama': 'Kökü olmayan kelimeler (harf, zamir, özel ad vb.)', 'kelimeler': koksuz}))
    kd = os.path.join(taban, 'kuranda_yok', 'kelimeler')
    os.makedirs(kd, exist_ok=True)
    for ad_, dugum in d['kelime_dosyalari'].items():
        with open(os.path.join(kd, ad_ + '.json'), 'w', encoding='utf-8') as f:
            f.write(okunur(dugum))
    d['sayilar']['kelime_dosyasi'] = len(d['kelime_dosyalari'])
    d['sayilar']['kelime_dagitimi'] = [KS.kelimeleri_dagit(True)[1:]]
    for ad in ('kuranda_var', 'kuranda_yok'):
        with open(os.path.join(taban, ad, 'FIHRIST.json'), 'w', encoding='utf-8') as f:
            f.write(okunur({'sayilar': d['sayilar'], 'alanlar_kokler': ['dosya', 'kok', 'kelime_sayisi', 'mustak_satiri'], 'kokler': fih[ad],
                            'tasnif_agaci': tasnif_ozeti(agac), 'mana_tasnif_agaci': awn_agaci(aw), 'mana_tasnif_gomme_agaci': mana_agaci(mt), 'muhassas_agaci': muhassas_agaci(mh), 'kolekzifikasyon_agi': {'yontem': 'bir kökün altında birlikte görülen WordNet kavram çiftleri (4. ata basamağı), dizelge adları farklı kavramlar, en az 4 kökte, ilk 3000 çift (ilk geçiş)', 'cift_sayisi': len(col), 'ciftler': [{'a': a_, 'b': b_, 'kok_sayisi': n_, 'benzerlik': sc_, 'ornek_kokler': ks_} for a_, b_, n_, sc_, ks_ in col]}, 'hakikat_mecaz_ozeti': {'kok': len(as_), 'mecazli_kok': sum(1 for v in as_.values() if v['mecaz_var'])}, 'prototip_yayilim_ozeti': {'kok': len(pt), 'halka_dagilimi': dict(collections.Counter(y['halka'] for v in pt.values() for y in v['yayilim']))}, 'ses_mana_agaci': {'kaynak': 'Cebel (fasıl = ilk iki harf; her fasılın ortak mihverî manası ve ses izahı kök dosyalarında)', 'fasil_sayisi': len(cbag), 'kok': sum(len(v) for v in cbag.values()), 'fasil': {f: len(v) for f, v in sorted(cbag.items())}}, 'kelime_kok': kelime_kok if ad == 'kuranda_var' else {}}))
    for ad in ('kuranda_var', 'kuranda_yok'):
        KS.fihrist(os.path.join(taban, ad))
    print(d['sayilar'], {k: len(v) for k, v in fih.items()}, {k: v // 1024 // 1024 for k, v in toplam.items()}, 'MB')


if __name__ == '__main__':
    yaz()
