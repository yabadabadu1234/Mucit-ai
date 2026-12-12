import sys, os, json, time, re, pathlib, urllib.request, urllib.error
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_taslak as T, kok_sayfasi_yaz as K, kok_sayfasi_denetle as D, ek_bloklar as E

ADRES = 'https://evren-llmapi.ssyz.org.tr/v1/chat/completions'
MODEL = os.environ.get('EVREN_MODEL', 'qwen3.8-flash-next')
ANAHTAR = os.environ['EVREN_KEY']
KAYIT = pathlib.Path(os.environ.get('QWEN_KAYIT', '/tmp/qwen_kayit'))
KAYIT.mkdir(parents=True, exist_ok=True)

SISTEM = """Sen bir Osmanlı müderrisi üslûbuyla yazan, kaynağa sadık bir lügat âlimisin. Görevin, bir Arapça kökün sayfasını, aşağıda verilen kaynak metinlerden kurmaktır. Cevabını yalnız tek bir JSON nesnesi olarak ver; JSON dışında hiçbir şey yazma.

KAİDELER (hepsi bağlayıcıdır):
1. KAYNAĞA SADAKAT: Yalnız sana verilen kaynak metinlerde görülen şeyleri yaz. Kaynakta olmayan beyit, âyet, müellif nisbeti, kelime ve mana UYDURMA. "İbn Fâris şöyle der" diyorsan o cümle İbn Fâris metninde mutlaka bulunmalıdır. Kur'ân âyetini yalnız kaynak metinlerde geçiyorsa an. Yorum yazabilirsin, fakat yorumu bir kaynağa nisbet etme; yorum cümlesi için "bu yorumdur" türü işaret koyma.
2. KAYNAK ETİKETİ: Her bloğun "kaynak" alanına yalnız o bloğu yazarken gerçekten kullandığın ve sana verilmiş kaynakların adlarını yaz: Mekâyîs (İbn Fâris), Cebel, Esâsü'l-Belâğa (Zemahşerî), EtymArab, Vikisözlük, lügatler. Verilmemiş kaynağın adını yazma.
3. ÜSLÛP: Osmanlı müderris nesri: sade ve yerleşmiş Osmanlıca kelimeler (sual, cevap, mana, hâl, maksat, gaye, mukteza, münasebet, alâka, taksim, usul, ihtimal, kaide, mesele, mevzu), hüküm cümleleri -dır/-dir kipinde, fail-mef'ûl-fiil belli, kırık, devrik, kelimesi kelimesine çeviri kokan cümle YOK. Gündelik dil ("tam yerinde", "çok uygun") yok. Her bölüm okuyanı ilk cümlede nereye götürdüğünü söyleyen bir girizgâhla açılır. Okuyan hiçbir ismi ve terimi bilmiyor sayılır. Umumî hükümde tekil değil "bütün X'ler", "her X" de.
4. DOLGU YASAK: "kayıt yoktur", "kaynak yoktur", "bulunmaz", "ikinci kaynak yok", "kayıt vermez", "kaynak sınırlıdır", "uydurmaz" gibi süreç ve boşluk cümleleri YASAKTIR. Söyleyecek gerçek içeriğin yoksa o alan için null yaz; alanı dolgu ile doldurma.
5. KESİNLİK DERECESİ ve "bu kaynaktan alınmıştır" notları yazma.
6. SUÂL-CEVAP: Her bloğun bir suâli vardır; suâl doğal Türkçe, tek cümle, tek mesele, "?" ile biter. "müştak", "kalıp", "sınıf", "söylen", "kaç kere", "kaç defa", "hangi kelimeler" kelimelerini suâlde kullanma.
7. OKUNUŞ: Arapça kelimeyi Latin harfle yazarken harfi harfine doğru oku (أنف = enf, بِأَنْفِهِ = bi-enfihî). Okunuşundan emin değilsen Latin yazma, yalnız Arapçasını ve Türkçesini ver.
8. BEYİT VE ÂYET ÇEVİRİSİ: Kaynaktaki beyti kelimesi kelimesine çevir; kelimenin kaynakta açıklanmayan manasını kendin icat etme (meselâ kökün kendi manasından ayrı bir mana yükleme), beyte kaynakta olmayan kabile, şöhret, koku gibi hikâye ekleme. Kaynak beyti açıklamıyorsa yalnız çeviriyi ver, yorum ekleme.
9. NİSBET SINIRI: Bir kaynağın dediğinden fazlasını o kaynağa söyletme. Vikisözlük'ün "uncertain" kaydı kökenin yerlisi mi olduğuna dairdir; kök ile başka bir kök arasında "kesin bağ belirsiz" diye bir hüküm kaynakta yoksa yazma. EtymArab ve Vikisözlük cümlelerini yalnız kendi kayıtlarındaki kadar aktar.
10. ÜSLÛP SIKILIĞI: "Yani", "Burada", "Bu da", "Zira bu" gibi konuşma bağlarıyla cümle başlatma; ilk cümle doğrudan hükümdür; her cümle bir önceki cümleyle "binâenaleyh, lâkin, zîrâ, hâlbuki" gibi ilim dili bağlaçlarıyla örülür.
11. ZEMAHŞERÎ BEYTİ: Beyti Türkçeye ÇEVİRME ve açıklama; Arapçasını aynen aktar ve yalnız "Zemahşerî şu beyti de nakleder" de. Beyitteki kelimelere kendi kök anlamını yükleme.
12. KELİME SINIRI: Metne yazdığın her Arapça kelime sana verilen kaynak metinlerde AYNEN geçmelidir. Kaynakta görmediğin bir türev (bir mastar, cemi ya da bâb kalıbı) YAZMA; kendi lügat bilgini bu sayfaya karıştırma.
13. Vikisözlük cümlesi: kaydın kendi sözleriyle aktar; "kesin bağ belirsiz" gibi eklemeler yapma. Cümle başında "Yani" ve "Burada" yazma.

SAYFANIN BLOKLARI (JSON anahtarları):
- "baslik": "X (mana) ile Y (mana) aynı kökten nasıl gelir? (ك-د-ح)" kalıbında başlık suâli; kökün harfleri sonda parantez içinde tire ile.
- "sahne": {"sual": "<Harf-adları-tire ile> köküne adını veren sahne nedir?", "cevap": ...} Kökün asıl sahnesini (resmini) anlat: İbn Fâris ve Cebel ne der, sonra "Resim şudur: ..." diye somut bir sahne kur. En az 60 kelime. ت ve ط harflerini harf adında ayırt et: tâ (ت), ṭâ (ط).
- "sahne_kaynak": bu bloğun kaynakları.
- "dallanma": "Kök N dala ayrılır. Birinci dal ...: kelime (Arapça yazılış, Türkçe karşılığı), ... Kur'ân'da geçer: «...» (Arapça âyet, Türkçesi, sûre numarası)..." kalıbıyla kökün bütün dallarını ve kelimelerini sırala. En az 60 kelime. Cümle sonuna ayrıca "gecis" alanında yazılacak şeyi KOYMA.
- "dallanma_kaynak": kaynakları.
- "gecis": "Geçiş türleri: ..." ile başlayan tek cümle: hangi dalın hakîkî çekirdek, hangisinin mecâz, teşbih, özelleşme, ad aktarması, ayrı ödünç yolu olduğunu SADECE kaynakların kendi ayrımına dayanarak yaz (örn. Zemahşerî'nin hakikat ve mecâz kolları, İbn Fâris'in «teşbihle» demesi). Kaynak bir şey demiyorsa etiket koyma; etiketi kendin uydurma.
- "asil": {"sual": "X ile Y neden aynı kökte toplanmıştır?", "cevap": ..., "kaynak": ...} Dalların neden aynı kökte toplandığı: kaynakların kendi gerekçesi (Cebel bunu çoğunlukla açıkça yazar). En az 60 kelime.
- "asillik": {"sual": ..., "cevap": ...} veya null: yabancı asıllılık, Sâmî akrabalar ve ödünç yolu (EtymArab, Vikisözlük). YALNIZ "ROLLER" kısmında asillik istenmişse yaz, en az 60 kelime.
- "yelpaze": string veya null: EtymArab'ın mânâ yelpazesi (BAH2008) ve kök maddesi kayıtlarının özeti. YALNIZ yelpaze istenmişse; en az 25 kelime.
- "zemahseri": string veya null: Zemahşerî'nin (Esâsü'l-Belâğa) hakikat ve mecâz kollarının Türkçe tercümesi: örnek cümleler ve beyitler (Arapçasını verme, Türkçe karşılığıyla ver; kaynakta olmayan beyit yazma). YALNIZ zemahseri istenmişse; en az 60 kelime.
- "girmeyen": string veya null: "Bu sahneye girmeyen manalar hangileridir?" Sahnenin DIŞINDA kalan, kaynakların kökün çekirdeğine bağlamadığı gerçek manalar ve yabancı hemyazılı kelimeler. Sahnenin içindeki dalları tekrar etme; başka köke ait kelimeyi bu köke bağlama. Gerçek dış mana yoksa null. En az 20 kelime.
- "uzlasma": string veya null: İbn Fâris, Cebel ve Zemahşerî'nin hangi noktada birleştiği ve hangi noktada ayrıldığı; ayrılma varsa gerekçesiyle. En az iki kaynak bu kökü işlemişse yaz; tek kaynak varsa null. En az 20 kelime.

ÇIKTI ŞEKLİ: {"baslik":..., "sahne":{"sual":...,"cevap":...}, "sahne_kaynak":..., "dallanma":..., "dallanma_kaynak":..., "gecis":..., "asil":{"sual":...,"cevap":...,"kaynak":...}, "asillik":{...}|null, "yelpaze":...|null, "zemahseri":...|null, "girmeyen":...|null, "uzlasma":...|null}
"""

EMSAL = None

def emsal():
    global EMSAL
    if EMSAL: return EMSAL
    t = json.load(open(T.TASLAK / 'كدر.json', encoding='utf-8'))
    c = {'baslik': t['baslik_suali']}
    for b in t['bloklar']:
        r = b.get('rol')
        if r == 'sahne': c['sahne'] = {'sual': b['sual'], 'cevap': b['cevap']}; c['sahne_kaynak'] = b['kaynak']
        elif r == 'dallanma':
            i = b['cevap'].find('Geçiş türleri')
            c['dallanma'] = b['cevap'][:i].strip(); c['gecis'] = b['cevap'][i:]; c['dallanma_kaynak'] = b['kaynak']
        elif r == 'asil_hukum': c['asil'] = {'sual': b['sual'], 'cevap': b['cevap'], 'kaynak': b['kaynak']}
        elif r == 'asillik': c['asillik'] = {'sual': b['sual'], 'cevap': b['cevap']}
        elif r in ('yelpaze', 'zemahseri', 'girmeyen', 'uzlasma'): c[r] = b['cevap']
    EMSAL = c
    return c

def cagri(mesajlar, bekle_azami=300):
    govde = json.dumps({'model': MODEL, 'messages': mesajlar, 'max_tokens': 20000, 'temperature': 0.3, 'stream': True, 'thinking': False}).encode()
    for deneme in range(12):
        r = urllib.request.Request(ADRES, data=govde, headers={'X-API-Key': ANAHTAR, 'Content-Type': 'application/json'})
        try:
            parca = []; fr = None; ev = {}
            with urllib.request.urlopen(r, timeout=bekle_azami) as f:
                for satir in f:
                    satir = satir.decode('utf-8', 'replace').strip()
                    if not satir.startswith('data:'): continue
                    v = satir[5:].strip()
                    if v == '[DONE]': break
                    j = json.loads(v)
                    if j.get('usage'): ev = j['usage'].get('evren', {})
                    if j.get('choices'):
                        ch = j['choices'][0]
                        parca.append((ch.get('delta') or {}).get('content') or '')
                        fr = ch.get('finish_reason') or fr
            return ''.join(parca), fr, ev
        except urllib.error.HTTPError as e:
            s = e.code; g = e.read().decode('utf-8', 'replace')[:300]
            if s in (429, 503):
                time.sleep(30); continue
            raise RuntimeError('API %s %s' % (s, g))
        except (urllib.error.URLError, TimeoutError, ConnectionError, __import__('http.client').client.HTTPException):
            time.sleep(15)
    raise RuntimeError('API denemeleri tükendi')

def kaynak_metni(kok):
    d = K.kok_json(kok); t = T.taslak(kok)
    s = ['KÖK: %s' % kok, 'ESAS MANALAR (lügat özeti): %s' % d.get('esas_manalar'), 'SINIF: %s' % d.get('sinif')]
    s.append('MEKÂYÎS (İbn Fâris, Türkçe): %s' % (K.temiz(d['mekayis'][0].get('metin_tr', '')) if d.get('mekayis') else 'VERİLMEMİŞTİR'))
    s.append('CEBEL (Türkçe): %s' % (K.temiz((d.get('cebel') or {}).get('mihveri_tr', '')) or 'VERİLMEMİŞTİR'))
    s.append("ZEMAHŞERÎ (Esâsü'l-Belâğa, Arapça asıl): %s" % (json.dumps(d.get('zemahseri'), ensure_ascii=False) if d.get('zemahseri') else 'VERİLMEMİŞTİR'))
    e = d.get('etymarab') or {}
    s.append('ETYMARAB kök maddesi: %s | mânâ yelpazesi: %s' % (K.temiz(e.get('kok_maddesi_tr', '')) or 'VERİLMEMİŞTİR', e.get('anlam_tayfi_en')))
    s.append('VİKİSÖZLÜK etimolojileri: %s' % ([x['metin'] for x in (d.get('vikisozluk_etimolojiler') or []) if x.get('metin')] or 'VERİLMEMİŞTİR'))
    s.append('KUR\'ÂN KAYDI: %s' % json.dumps(d.get('kuran'), ensure_ascii=False)[:1500])
    oto = [b for b in t['bloklar'] if b.get('otomatik')]
    s.append('LÜGAT MADDELERİ (Kamus, Vankulu, Kubbealtı, Luggat):\n' + '\n'.join('- %s: %s' % (b['sual'], b['cevap'][:900]) for b in oto))
    roller = [b.get('rol') for b in t['bloklar'] if b.get('rol') and not b.get('otomatik')]
    return '\n'.join(s), roller

def bilinen(kok):
    d = K.kok_json(kok)
    ok = {'Mekâyîs': bool(d.get('mekayis')), 'Cebel': bool((d.get('cebel') or {}).get('mihveri_tr')), "Esâsü'l-Belâğa": bool(d.get('zemahseri')), 'Zemahşerî': bool(d.get('zemahseri')), 'EtymArab': bool(d.get('etymarab')), 'Vikisözlük': bool(d.get('vikisozluk_etimolojiler') or d.get('vikisozluk'))}
    return ok

def kaynak_yoklama(kok, c):
    ok = bilinen(kok); h = []
    def etiket(x, ad):
        for a in re.split(r'[;,]', x or ''):
            a = a.strip()
            if a in ok and not ok[a]: h.append('%s: kaynak etiketi "%s" bu kök için verilmemiş bir kaynaktır' % (ad, a))
    etiket(c.get('sahne_kaynak'), 'sahne_kaynak'); etiket(c.get('dallanma_kaynak'), 'dallanma_kaynak')
    etiket((c.get('asil') or {}).get('kaynak'), 'asil.kaynak')
    return h

def _sade(x):
    return re.sub(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]', '', x).replace('أ','ا').replace('إ','ا').replace('آ','ا').replace('ٱ','ا')

def kelime_yoklama(kaynak, c):
    kay = _sade(kaynak)
    metin = json.dumps(c, ensure_ascii=False)
    h = []
    for t in sorted(set(re.findall(r'[\u0621-\u064A\u0671-\u06D3]{2,}', _sade(metin)))):
        if t in kay: continue
        if len(t) > 3 and t[0] in 'وفبلك' and t[1:] in kay: continue
        if len(t) > 4 and t[:2] in ('ال','لل','وال','بال') and t[2:] in kay: continue
        h.append(t)
    out = []
    for t in h[:8]:
        for cum in re.split(r'(?<=[.;:])\s+|(?<=\))\s*,', metin):
            if t in _sade(cum): out.append('"%s" kelimesi kaynaklarda geçmiyor; şu yerde, kaldır veya Arapçasız yaz: ...%s...' % (t, cum[-140:])); break
    for b in (c.get('zemahseri'), c.get('asillik') and c['asillik'].get('cevap'), c.get('uzlasma'), c.get('sahne', {}).get('cevap'), c.get('asil', {}).get('cevap')):
        for cum in re.split(r'(?<=[.!?])\s+', b or ''):
            if re.match(r'(Yani|Burada|Bu da)\b', cum): out.append('Cümle "%s" ile başlıyor, yasak bağ: %s' % (cum.split()[0], cum[:50]))
    for m in re.finditer(r'«[^»]*/[^»]*»\s*\(([^)]*)\)', c.get('zemahseri') or ''):
        out.append('Beyit ÇEVRİLMEMELİ: «...» beyitten sonra gelen parantezli Türkçe çeviriyi kaldır, yalnız beyti aynen ver: (%s...' % m.group(1)[:50])
    if 'kesin bir etimolojik' in metin or 'kesin bağ' in metin: out.append('Vikisözlük\'e kaynakta olmayan "kesin bağ belirsiz" hükmü yüklenmiş')
    return out

def json_cikar(m):
    m = m.strip()
    m = re.sub(r'^```(?:json)?', '', m).strip(); m = re.sub(r'```$', '', m).strip()
    i = m.find('{'); j = m.rfind('}')
    return json.loads(m[i:j + 1])

def yaz(kok, c, roller):
    import doldur as DL
    pp = T.TASLAK / (kok + '.json')
    if not pp.exists(): json.dump(T.taslak(kok), open(pp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    pozitif = lambda r: roller and r in roller
    asillik = (c['asillik']['sual'], c['asillik']['cevap']) if c.get('asillik') and 'asillik' in roller else None
    yel = c.get('yelpaze') if 'yelpaze' in roller else None
    zem = c.get('zemahseri') if 'zemahseri' in roller else None
    ok = DL.doldur(kok, c['baslik'], (c['sahne']['sual'], c['sahne']['cevap']), c['dallanma'] + ' ' + c['gecis'], (c['asil']['sual'], c['asil']['cevap'], c['asil']['kaynak']), asillik, yel, zem, c.get('sahne_kaynak'), c.get('dallanma_kaynak'))
    p = T.TASLAK / (kok + '.json')
    t = json.load(open(p, encoding='utf-8'))
    t['bloklar'] = [b for b in t['bloklar'] if b.get('rol') not in ('girmeyen', 'uzlasma')]
    if c.get('girmeyen'): t['bloklar'].append(dict(sual='Bu sahneye girmeyen manalar hangileridir?', cevap=c['girmeyen'], kaynak='', rol='girmeyen'))
    if c.get('uzlasma'): t['bloklar'].append(dict(sual='İbn Fâris, Cebel ve Zemahşerî bu kökte nerede birleşir, nerede ayrılır?', cevap=c['uzlasma'], kaynak='', rol='uzlasma'))
    VARSAYILAN = {'zemahseri': 'Zemahşerî (çeviri)', 'yelpaze': 'EtymArab', 'asillik': 'Vikisözlük; EtymArab', 'sahne': 'Mekâyîs; Cebel', 'dallanma': 'Mekâyîs; Cebel', 'asil_hukum': 'Cebel; Mekâyîs'}
    for b in t['bloklar']:
        if b.get('rol') in VARSAYILAN and not (b.get('kaynak') or '').strip(): b['kaynak'] = VARSAYILAN[b['rol']]
    E.etiketle(t)
    json.dump(t, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return D.denetle(kok)

def kok_yaz(kok):
    kaynak, roller = kaynak_metni(kok)
    mesajlar = [{'role': 'system', 'content': SISTEM + '\n\nEMSAL SAYFA (yalnız biçim, uzunluk ve üslûp örneği; içeriği kopyalama):\n' + json.dumps(emsal(), ensure_ascii=False)},
                {'role': 'user', 'content': 'ROLLER (bu köke yazılacak isteğe bağlı bloklar): %s\n\n%s' % (roller, kaynak)}]
    son = None
    for tur in range(4):
        onbellek = KAYIT / ('%s_%d.txt' % (kok, tur))
        if onbellek.exists() and os.environ.get('QWEN_ONBELLEK'): m, fr, ev = onbellek.read_text(encoding='utf-8'), None, {}
        else: m, fr, ev = cagri(mesajlar)
        (KAYIT / ('%s_%d.txt' % (kok, tur))).write_text(m, encoding='utf-8')
        try: c = json_cikar(m)
        except Exception as ex:
            mesajlar += [{'role': 'assistant', 'content': m}, {'role': 'user', 'content': 'Çıktı geçerli JSON değil (%s). Yalnız tam JSON nesnesini ver.' % ex}]; continue
        h = []
        for r in ('sahne', 'dallanma', 'gecis', 'asil', 'baslik'):
            if not c.get(r): h.append('"%s" alanı eksik' % r)
        for r in ('asillik', 'yelpaze', 'zemahseri'):
            if r in roller and not c.get(r): h.append('"%s" istenmişti, boş bırakılamaz' % r)
        if not h:
            h = kaynak_yoklama(kok, c) + kelime_yoklama(kaynak, c)
        if not h:
            try: h = yaz(kok, c, roller)
            except Exception as ex: h = ['yazım hatası: %s' % ex]
        print(kok, 'tur', tur, 'KABUL' if not h else 'RED', ev.get('credits_charged_cr'), h[:6], flush=True)
        if not h: return True
        mesajlar += [{'role': 'assistant', 'content': m}, {'role': 'user', 'content': 'Denetçi şunları reddetti:\n- ' + '\n- '.join(h) + '\nKaideleri bozmadan düzeltilmiş TAM JSON nesnesini yeniden ver.'}]
    return False

if __name__ == '__main__':
    if sys.argv[1] == '--kaynak':
        k, r = kaynak_metni(sys.argv[2]); print(k); print('\nROLLER:', r)
    elif sys.argv[1] == '--elle':
        kok = sys.argv[2]; c = json.load(open(sys.argv[3], encoding='utf-8'))
        kaynak, roller = kaynak_metni(kok)
        h = kaynak_yoklama(kok, c) + kelime_yoklama(kaynak, c)
        for r in ('asillik', 'yelpaze', 'zemahseri'):
            if r in roller and not c.get(r): h.append('%s istenmişti' % r)
        if not h: h = yaz(kok, c, roller)
        print(kok, 'KABUL' if not h else 'RED', h)
    else:
        sonuc = {}
        for k in sys.argv[1:]:
            sonuc[k] = kok_yaz(k)
        print(sonuc)
