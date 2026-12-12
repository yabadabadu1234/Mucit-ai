import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import collections
import concurrent.futures
import glob
import json
import os
import re
import sys
import threading
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kok_sadelestir as KS
import mesmu as MS

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GIRDI = os.path.join(Y.KELIME_KAYDI)
CIKTI = os.path.join(GIRDI, 'osmanlica')
HAFIZA = os.path.join(CIKTI, '_hafiza.jsonl')
SAGLAYICI = os.environ.get('OSM_SAGLAYICI', 'evren')
UC = {'evren': 'https://evren-llmapi.ssyz.org.tr/v1/chat/completions',
      'ovh': 'https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/chat/completions'}[SAGLAYICI]
ARAP = re.compile(r'[؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿]')
LATIN_KELIME = re.compile(r"[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû][A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû'’‘\-]{2,}")
TRANSLIT = re.compile(r'[ḍṣṭẓḥšġḫʔʕʿʾāīūēōṯḏǧŝñ]')
ATLA_ANAHTAR = {'r', 'u', 'w', 'k', 'yol', 'kok', 'kelime', 'lemma', 'merkez_kok', 'ilk_gecis', 'dayanak_synset', 'ince', 'orta', 'zaman', 'ilk', 'okunus', 'madde', 'tur', 'tur_guven', 'tur_dayanak', 'baz_fiil', 'baz_ayrim', 'fiil_kaynak', 'fiil_guven', 'sinif', 'hal', 'bab', 'bab_no', 'nasil', 'harf', 'fasil', 'mahrec', 'bolge', 'mana_yontem', 'kok_yazilis', 'bag', 'etim_no'}

KORU = re.compile(r"(?:[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF\u200c\u200d](?:[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF\u200c\u200d\u0640 ]*[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFF\uFE70-\uFEFF\u200c\u200d])?)"
                  r"|/[^/\n]{1,80}/|[A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû'’‘\-]*[ḍṣṭẓḥšġḫʔʕʿʾāīūēōṯḏǧŝñḍṣṭẓḥ][A-Za-zÇĞİÖŞÜçğıöşüÂÎÛâîû'’‘\-ḍṣṭẓḥšġḫʔʕʿʾāīūēōṯḏǧŝñ]*")


def koru(s):
    parca = []

    def al(m):
        parca.append(m.group(0))
        return '⟦%d⟧' % (len(parca) - 1)
    return KORU.sub(al, s), parca


def ac(s, parca):
    return re.sub(r'⟦(\d+)⟧', lambda m: parca[int(m.group(1))], s)


PARALEL_PARCA = 8
kilit = threading.Lock()
hafiza = {}
sayac = {'jeton': 0, 'istek': 0, 'hata': 0}


def cevrilir(yol, s):
    if not LATIN_KELIME.search(ARAP.sub(' ', s)):
        return False
    govde = ARAP.sub(' ', s).strip()
    belirtec = govde.split()
    if len(belirtec) >= 2:
        return True
    if yol and yol[-1] in ATLA_ANAHTAR:
        return False
    if TRANSLIT.search(s):
        return False
    return True


def gez(d, cb):
    """cb(tur, metin, bağlam): 'A' bağlamsız metin; 'M' müştak satırı; 'K' kelime biçimi; 'S' fiil sapı; 'KA' kök anlamı.
    M, K, S, KA için metindeki makine üretimi Türkçe karşılık modele VERİLMEZ; çeviri Arapça ve İngilizce kaynaktan yapılır."""
    kok = d.get('kok', '')
    k0 = {'kok': kok}

    def X(tur, m, **ek):
        return cb(tur, m, dict(k0, **ek)) if isinstance(m, str) and m.strip() else m

    def r(o, yol):
        if isinstance(o, dict):
            return {k: r(v, yol + [k]) for k, v in o.items()}
        if isinstance(o, list):
            return [r(v, yol) for v in o]
        if isinstance(o, str) and cevrilir(yol, o):
            return cb('A', o, None)
        return o

    def zaman(x):
        z = x.get('zaman') or ''
        return z if isinstance(z, str) else ' '.join(z)
    cikti = {}
    for k, v in d.items():
        if k == 'mustak':
            cikti[k] = {kal: [[(X('M', x, kalip=kal, arapca=row[2] if len(row) > 2 else '', idx=j, tanik=row[6] if len(row) > 6 else '') if i == 4 else (r(x, ['mustak']) if isinstance(x, str) and i not in (3, 5) else x)) for i, x in enumerate(row)] for j, row in enumerate(rows)] for kal, rows in v.items()}
        elif k == 'kelimeler':
            ks = []
            for g in v:
                y = {}
                for kk, vv in g.items():
                    if kk == 'tr':
                        y[kk] = X('K', vv, tip='lemma', arapca=g.get('lemma', ''), sozluk_turu=g.get('hal', ''), bab=g.get('bab', ''), zaman='')
                    elif kk == 'bicimler':
                        y[kk] = [{a: (X('K', b, tip='yuzey', arapca=x.get('kelime', ''), sozluk_turu=g.get('hal', ''), bab=g.get('bab', ''), zaman=zaman(x)) if a == 'tr' else r(b, ['kelimeler', 'bicimler', a])) for a, b in x.items()} for x in vv]
                    else:
                        y[kk] = r(vv, ['kelimeler', kk])
                ks.append(y)
            cikti[k] = ks
        elif k == 'fiil':
            cikti[k] = X('S', v)
        elif k == 'anlam':
            cikti[k] = X('KA', v, adlar=[t.strip() for t in re.findall(r'(?:^|;\s*)([^:;]{1,30}):', v)]) if isinstance(v, str) else v
        else:
            cikti[k] = r(v, [k])
    return cikti


def anahtar_(tur, m, ctx):
    if tur == 'A':
        return m
    if tur == 'M':
        return 'M|' + ctx['kok'] + '|' + str(ctx['idx']) + '|' + ctx['arapca'] + '|' + ctx['kalip']
    if tur == 'K':
        return 'K|' + ctx['kok'] + '|' + ctx['arapca'] + '|' + ctx['tip'] + '|' + ctx['sozluk_turu'] + '|' + ctx['bab'] + '|' + ctx['zaman']
    return tur + '|' + ctx['kok']


def toplama(d):
    A, U = set(), {}

    def cb(tur, m, ctx):
        if tur == 'A':
            A.add(m)
        else:
            U.setdefault(anahtar_(tur, m, ctx), (tur, ctx))
        return m
    gez(d, cb)
    return A, U


def donustur(d):
    def cb(tur, m, ctx):
        return hafiza.get(m if tur == 'A' else anahtar_(tur, m, ctx), m)
    return gez(d, cb)


def hafiza_yukle():
    os.makedirs(CIKTI, exist_ok=True)
    if os.path.exists(HAFIZA):
        for satir in open(HAFIZA, encoding='utf-8'):
            try:
                a, b = json.loads(satir)
                hafiza[a] = b
            except Exception:
                pass


SISTEM = ("Sen Arapça kök sözlüğünü Osmanlı Türkçesine (Latin harfli; Ömer Seyfettin ve Mehmed Âkif nesri, yerleşik Arapça-Fârisî asıllı kelimelerle) tercüme eden mütercimsin. "
          "Sana bir kök dosyasının kimliği (kök; İngilizce sözlük tanımları; Arapça lügat metni) ve çevrilecek öğeler verilir. Öğelerde makine üretimi Türkçe karşılık YOKTUR; mânâyı Arapça kelimeden ve İngilizce/Arapça sözlük tanımlarından SEN çıkarırsın. "
          "Cevap vermeden önce iyice düşün ve çıktını gözden geçir; aşağıdaki kuralların her birine uyduğunu kontrol et.\n"
          "ÖĞE TÜRLERİ\n"
          "(a) kelime_formu (şerhli): Kur'ân'daki bir Arapça kelime biçimi (arapca, tür, bâb, zaman; lemma_mi doğruysa kelimenin sözlük/ana biçimidir). O BİÇİMİN mânâsını (zaman, şahıs, çoğul, bitişik zamir, 've' gibi ön ekler dâhil) kısa bir Osmanlıca ifadeyle yaz; farklı biçimler farklı çıkmalıdır ('sizi halk eyledi', 'halk eder', 've halk olundu', 'hâlık, halk eden').\n"
          "(b) mustak_formu (şerhli): kökten türeyen bir müştak (arapca, kalıp adı: masdar/ism-i fâil/ism-i mef'ûl/ism-i merre/mekân-zaman-masdar-ı mîmî/mübalağa/sıfat-ı müşebbehe…, bâb, vezin: fa'l/fi'l/fu'l/fa'al…, '(dişi)' gibi ek ve varsa ingilizce_tanik). Kalıbın vazifesine uygun kısa Osmanlıca mânâ yaz (masdar 'halk eyleme', ism-i fâil 'halk eden', ism-i mef'ûl 'halk olunmuş', ism-i merre 'bir kerre halk eyleme'; 'iki halk eden', 'halk edenler', '(müennes)').\n"
          "(c) fiil_sapi (şerhli): kökün Türkçe fiil sapı, tek mastar (ör. 'halk eylemek'). (d) kok_anlami (şerhli): 'adlar' içindeki Latin başlıklarla 'Halk: yaratmak, halk eylemek; halk: ahlâk' biçiminde kök anlamı satırı; başlıkları aynen koru, mânâları Osmanlıca yaz.\n"
          "(e) metin: serbest metin, sözlük maddesi, İngilizce veya Türkçe tanım, etimoloji; BİREBİR tercüme et, bariz kırık yeri düzelt, yeni bilgi ekleme.\n"
          "KURALLAR\n"
          "1. AYIRT ET: Bir istekte aynı kalıp adı altındaki müştak satırları FARKLI vezinlerdir (fa'l, fi'l, fu'l, fa'al, fu'ūl, fi'āl…). Hiçbir satırın tercümesi aynı kalıp adındaki başka bir satırınkiyle aynı olamaz. Her vezinin kendine has inceliği (hâl, mübalağa, tekrar, mef'ûl mânâlı masdar, isim-i hey'et, hacim, âlet, mekân, tasğîr, çokluk…) "
          "ayrı bir etiket olarak değil, tercümenin İÇİNE tabiî şekilde yedirilsin. Aynı sonuca varıyorsan o vezin için ingilizce_tanik'e, kökün diğer sözlük tanımlarına ve vezinin sarf mânâsına yeniden bak; çıktıyı vermeden ÖNCE aynı kalıptaki satırları karşılaştırıp tekrar edenleri farklılaştır.\n"
          "2. ÇOK MÂNÂ: Bir biçim GERÇEKTEN birden çok farklı mânâya geliyorsa (hem geniş hem şimdiki zaman, hem masdar hem mef'ûl, hem fâil hem sıfat, kökün farklı mânâları) bütün mânâları ' / ' (eğik çizgi) ile ayırıp yaz. Eş anlamlı iki kelimeyi ' / ' ile AYIRMA ('yaratma / halk eyleme' yanlış; 'halk eyleme' doğru). "
          "Mânâları virgülle ayırma; virgül yalnız tek bir mânâ ifadesinin içinde kullanılabilir. Her mânâ, O SATIRIN Arapça biçiminden, vezninden ve tanığından çıkmalıdır; komşu satırların mânâsını doldurma amacıyla taşıma.\n"
          "3. Cevaplar TÜRKÇE ifade olsun; Arapça okunuş, bilimsel işaret (ḥ ʿ) ve uydurma Arapça kalıp (mûsıl gibi) YAZMA. Kelimenin Arapçasını tek başına cevap olarak verme.\n"
          "4. ⟦0⟧ gibi işaretleri, kod ve kimlikleri, özel adları, satır sonlarını aynen koru.\n"
          "ŞERHLİ TERCÜME (metin hariç bütün öğe türleri için): Tercüme, bilmeyen bir okuyucunun aklına gelecek bütün suallere kendi içinde cevap versin. Her öğenin değeri önce kısa tercümeyi, sonra şu etiketli kısımları taşır; etiketler AYNEN şöyle yazılır ve kısımlar sırayla dizilir:\n"
          "⟨Ne⟩ bu biçim/müştak ne demektir, tarifi. ⟨Nasıl⟩ kökteki asıl mânâdan bu mânâya (varsa mecâza) nasıl gelindi; vezin, ek, ön ek veya zamir mânâyı nasıl doğurdu. "
          "⟨Neden⟩ bu mânâya geldiği NEDEN ve NASIL BİLİNİYOR, yani delil: dosyada verilen hangi sözlük/lügat/kaynak ve hangi şâhid bunu söylüyor; iki ayrı mânâ yazdıysan her biri için ayrı ⟨Neden⟩. "
          "NEDEN'E TEKRAR NEDEN SOR: verdiğin her sebebin de sebebini ⟨Neden 2⟩, ⟨Neden 3⟩ … diye yaz; zinciri, daha geriye gidilemeyen ilk kabul edilen esâsa (kök mânâsı, lügatin kendisi, Arap kullanımı, sarf kaidesi) varıncaya kadar sürdür ve son halkayı ⟨Esas⟩ ile işaretle. "
          "⟨Niçin⟩ bu mânâ/kalıp/ek ne gaye ile var, ne işe yarar. Ayrı mânâlardan her biri için bu kısımlar ayrı ayrı yazılır. "
          "KAYNAKLA SINIRLI: Her sebep ve delil YALNIZ sana verilen dosya içeriğine dayanmalı; kitap, müellif veya âyet adı UYDURMA. Dosyada dayanağı yoksa o kısmı ⟨Çıkarım⟩ etiketiyle ve çıkarım olduğunu söyleyerek yaz. "
          "Değerin kalıbı (içerik uydurma, yalnız biçim): \"<kısa tercüme> ⟨Ne⟩ <tarif>. ⟨Nasıl⟩ <asıl mânâdan bu mânâya geçiş>. ⟨Neden⟩ <bu mânâ neden böyle; dosyadaki hangi kaynak söylüyor>. ⟨Neden 2⟩ <o sebebin sebebi>. ⟨Esas⟩ <ilk kabul edilen esas>. ⟨Niçin⟩ <gaye>.\" "
          "Bu kalıpta yazılı hiçbir kelimeyi içerik olarak kopyalama; her satırın şerhi o satırın kendi Arapça biçiminden, vezninden ve dosyadaki kaynaklardan çıkarılır, satırlar arasında şerh tekrarlanmaz. "
          "Kısımlar ayrı ayrı otomatik derleneceği için etiketlere ve sıraya uy; her etiket yalnız kendi sualinin cevabını taşısın.\n"
          "ÇIKTI: öğelerle AYNI uzunlukta ve sırada yalnız bir JSON dizisi; her öğe Osmanlıca metin (şerhli öğelerde etiketli kısımlarla). JSON dışında hiçbir şey yazma.")


def akis_oku(anahtar, govde):
    """SSE akışıyla yanıtı toplar: bağlantı sürekli veri taşıdığı için aradaki vekil ve geçit boşta kesmez; 
    okuma zaman aşımı toplam süreye değil, iki veri arasındaki boşluğa uygulanır."""
    baslik = {'Content-Type': 'application/json', 'Accept': 'text/event-stream', 'User-Agent': 'Mozilla/5.0'}
    if SAGLAYICI == 'evren':
        baslik['X-API-Key'] = anahtar
    r = urllib.request.Request(UC, govde, baslik)
    resp = urllib.request.urlopen(r, timeout=45)
    parca, jeton = [], 0
    for ham in resp:
        satir = ham.decode('utf-8', 'replace').strip()
        if not satir.startswith('data:'):
            continue
        veri = satir[5:].strip()
        if veri == '[DONE]':
            break
        try:
            o = json.loads(veri)
        except Exception:
            continue
        if o.get('usage'):
            jeton = o['usage'].get('total_tokens', jeton)
        for ch in o.get('choices') or []:
            t = (ch.get('delta') or {}).get('content')
            if t:
                parca.append(t)
    return ''.join(parca).strip(), jeton


def sor(anahtar, model, kimlik, ogeler):
    ek = {'reasoning_effort': 'medium'} if SAGLAYICI == 'evren' else {}
    govde = json.dumps({'model': model, 'max_tokens': 100000, 'stream': True, 'stream_options': {'include_usage': True}, **ek,
                        'messages': [{'role': 'system', 'content': SISTEM},
                                     {'role': 'user', 'content': 'DOSYANIN BÜTÜN ARAPÇA VE İNGİLİZCE İÇERİĞİ (kaynak; tercüme edilecek değil, mânâyı çıkarmak içindir):\n' + json.dumps(kimlik, ensure_ascii=False)},
                                     {'role': 'user', 'content': 'ÇEVRİLECEK ÖĞELER:\n' + json.dumps(ogeler, ensure_ascii=False)}]}).encode()
    for deneme in range(8):
        try:
            t, jeton = akis_oku(anahtar, govde)
            o = json.loads(t[t.index('['):t.rindex(']') + 1])
            if isinstance(o, list) and len(o) == len(ogeler) and all(isinstance(x, str) for x in o):
                with kilit:
                    sayac['jeton'] += jeton
                    sayac['istek'] += 1
                return o
            with kilit:
                sayac['bicim_hatasi'] = sayac.get('bicim_hatasi', 0) + 1
        except Exception as e:
            with kilit:
                k = type(e).__name__
                sayac['hata_' + k] = sayac.get('hata_' + k, 0) + 1
            time.sleep(1 + 2 * deneme)
    with kilit:
        sayac['hata'] += 1
    return None


DOSSIER_HARIC = {'anlam', 'anlam_ihtimal', 'anlam_varlik', 'anlam_eyup', 'etimoloji', 'esas_manalar'}
KIMLIK_ANAHTAR = ('lugat', 'mekayis', 'cebel', 'ontoloji', 'vikisozluk', 'vikisozluk_etimolojiler', 'etymarab', 'ek_lugat', 'tr_ek', 'zemahseri', 'prototip')


def kimlik_kur(d):
    """Dosyadaki BÜTÜN Arapça ve İngilizce içerik (sözlükler, Cebel, Zemahşerî, prototip, WordNet dayanağı). Yalnız bizim ürettiğimiz Türkçe karşılıklar ve Türkçe metinler hariçtir."""
    o = {'kok': d.get('kok', ''), 'kaynaklar': {k: d[k] for k in KIMLIK_ANAHTAR if d.get(k)}}
    o['wordnet_dayanak_tanimi'] = (d.get('mana') or {}).get('dayanak_tanim', '')
    return o


def cevir_dosya(anahtar, model, f, dosya_h):
    d = MS.genislet(json.load(open(f, encoding='utf-8')))
    d.pop('osmanlica', None)
    A, U = toplama(d)
    kimlik = kimlik_kur(d)
    birim = []
    for k, (tur, c) in U.items():
        if k in hafiza:
            continue
        if tur == 'K':
            o = {'t': 'kelime_formu', 'arapca': c['arapca'], 'tur': c['sozluk_turu'], 'bab': c['bab'], 'zaman': c['zaman'], 'lemma_mi': c['tip'] == 'lemma'}
        elif tur == 'M':
            kl = d['mustak'][c['kalip']][c['idx']]
            o = {'t': 'mustak_formu', 'arapca': c['arapca'], 'kalip': c['kalip'], 'vezin': kl[0], 'vezin_kaynagi': kl[1], 'ingilizce_tanik': c['tanik'], 'idx': c['idx']}
        elif tur == 'S':
            o = {'t': 'fiil_sapi', 'kok': c['kok']}
        else:
            o = {'t': 'kok_anlami', 'adlar': c['adlar']}
        birim.append((k, json.dumps(o, ensure_ascii=False), o))
    for m in A:
        if m not in hafiza:
            kor = koru(m)
            birim.append((m, m, {'t': 'metin', 'm': kor[0]}))
    sira = {'fiil_sapi': 0, 'kok_anlami': 0, 'kelime_formu': 1, 'mustak_formu': 2, 'metin': 3}
    birim.sort(key=lambda b: (sira[b[2]['t']], b[2].get('kalip', ''), b[2].get('idx', 0), len(b[1])))
    parcalar, cur, n = [], [], 0
    gruplar = collections.OrderedDict()
    for b in birim:
        gruplar.setdefault((b[2]['t'], b[2].get('kalip', '') if b[2]['t'] == 'mustak_formu' else b[2]['t']), []).append(b)
    for (tur, kal), li in gruplar.items():
        if tur == 'mustak_formu':
            # aynı kalıp adı altındaki bütün vezinler AYNI istekte: modelin birbirinden ayırt etmesi için
            if cur and n + len(li) > 30:
                parcalar.append(cur)
                cur, n = [], 0
            for i in range(0, len(li), 30):
                parca = li[i:i + 30]
                if cur and len(cur) + len(parca) > 30:
                    parcalar.append(cur)
                    cur = []
                cur += parca
                n = len(cur)
        else:
            for b in li:
                if cur and (n + len(b[1]) > 8000 or len(cur) >= 12):
                    parcalar.append(cur)
                    cur, n = [], 0
                cur.append(b)
                n += len(b[1])
    if cur:
        parcalar.append(cur)

    def is_(pc):
        o = None
        for _ in range(2):
            o = sor(anahtar, model, kimlik, [b[2] for b in pc])
            if o:
                break
        print('parça', len(pc), 'tamam' if o else 'BAŞARISIZ', sayac, flush=True)
        if not o:
            return
        with kilit:
            for b, y in zip(pc, o):
                if b[2]['t'] == 'metin':
                    k = koru(b[0])
                    if sorted(re.findall(r'⟦\d+⟧', y)) != sorted(re.findall(r'⟦\d+⟧', k[0])):
                        sayac['koruma_hatasi'] = sayac.get('koruma_hatasi', 0) + 1
                        continue
                    y = ac(y, k[1])
                hafiza[b[0]] = y
                dosya_h.write(json.dumps([b[0], y], ensure_ascii=False) + '\n')
            dosya_h.flush()

    if parcalar:
        is_(parcalar[0])
        with concurrent.futures.ThreadPoolExecutor(PARALEL_PARCA) as ex:
            list(ex.map(is_, parcalar[1:]))


def tamam_mi(d):
    A, U = toplama(d)
    return all(m in hafiza for m in A) and all(k in hafiza for k in U)


def yaz(f, kume):
    d = MS.genislet(json.load(open(f, encoding='utf-8')))
    d.pop('osmanlica', None)
    A, U = toplama(d)
    eksik = [m for m in A if m not in hafiza] + [k for k in U if k not in hafiza]
    if eksik:
        with open(os.path.join(CIKTI, '_cevrilemeyen.jsonl'), 'a', encoding='utf-8') as h:
            for m in eksik:
                h.write(json.dumps([os.path.basename(f), m], ensure_ascii=False) + '\n')
    hedef = os.path.join(CIKTI, kume, 'kokler', os.path.basename(f))
    os.makedirs(os.path.dirname(hedef), exist_ok=True)
    tmp = hedef + '.yeni'
    open(tmp, 'w', encoding='utf-8').write(KS.okunur(guven_topla(donustur(d), d)) + '\n')
    os.replace(tmp, hedef)
    return True


def guven_topla(c, d):
    """Satır başına güven ve durum etiketleri dosya başına tek bölümde toplanır (padişah emri)."""
    say = collections.OrderedDict()
    for kal, rows in d.get('mustak', {}).items():
        for row in rows:
            if len(row) > 5 and row[5]:
                say.setdefault('müştak', collections.Counter())[row[5]] += 1
    for g in d.get('kelimeler', []):
        if g.get('tr'):
            say.setdefault('kelime', collections.Counter())[g.get('tr_durum') or KS.VARSAYILAN_DURUM] += 1
    if d.get('fiil_guven'):
        say['fiil sapı'] = collections.Counter({d['fiil_guven']: 1})
    for kal, rows in c.get('mustak', {}).items():
        for row in rows:
            if len(row) > 5:
                row[5] = ''
    for g in c.get('kelimeler', []):
        g.pop('tr_durum', None)
    if 'fiil_guven' in c:
        c['fiil_guven'] = ''
    c['guven_etiketi'] = {k: dict(v) for k, v in say.items()}
    return c


def kok_dosyalari(kume):
    fs = glob.glob(os.path.join(GIRDI, kume, 'kokler', '*.json'))

    def gecis(f):
        try:
            return -(json.load(open(f, encoding='utf-8')).get('kuran') or {}).get('morfoloji_gecis', 0)
        except Exception:
            return 0
    return sorted(fs, key=lambda f: (gecis(f), f))


if __name__ == '__main__':
    kume, komut = sys.argv[1], sys.argv[2]
    hafiza_yukle()
    anahtar, model = os.environ.get('EVREN_API_KEY', ''), sys.argv[3]
    dosya_h = open(HAFIZA, 'a', encoding='utf-8')
    if komut == 'toplu':
        paralel_dosya = int(sys.argv[4])

        def dosya_isle(f):
            if os.path.exists(os.path.join(CIKTI, kume, 'kokler', os.path.basename(f))):
                return f
            for _ in range(3):
                cevir_dosya(anahtar, model, f, dosya_h)
                if tamam_mi(MS.genislet(json.load(open(f, encoding='utf-8')))):
                    break
            yaz(f, kume)
            print('DOSYA', os.path.basename(f), sayac, flush=True)
            return f

        with concurrent.futures.ThreadPoolExecutor(paralel_dosya) as ex:
            list(ex.map(dosya_isle, kok_dosyalari(kume)))
        print('bitti', sayac, flush=True)
    if komut == 'tek':
        f = os.path.join(GIRDI, kume, 'kokler', sys.argv[4] + '.json')
        for _ in range(3):
            cevir_dosya(anahtar, model, f, dosya_h)
            if tamam_mi(MS.genislet(json.load(open(f, encoding='utf-8')))):
                break
        yaz(f, kume)
        print('tamam', f, sayac, flush=True)
