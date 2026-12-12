import json
import re
import sys
import unicodedata

HAREKE = re.compile('[ً-ْٰـ]')


def sade(s):
    return HAREKE.sub('', s)


def kok_bul(d):
    for t in d.get('etymology_templates', []) or []:
        if t.get('name') == 'ar-rootbox':
            a = t.get('args', {})
            harfler = [a[k] for k in sorted(a, key=lambda x: int(x) if x.isdigit() else 99) if k.isdigit()]
            if harfler:
                return ''.join(h.replace(' ', '') for h in harfler)
    for s in d.get('senses', []):
        for c in s.get('categories', []) or []:
            m = re.match(r'Arabic terms belonging to the root (.+)', c.get('name', ''))
            if m:
                return m.group(1).replace(' ', '')
    return None


# Fiil çekimi maddelerinde (ar-verb form) Vikisözlük kök kutusu yoktur; başlıkta yalnız
# çekimin bağlı olduğu fiilin mazi sîgası ile bâbı yazar: "+أَبَاحَ<IV>". Bu yazı kök değildir.
# Eskiden kok_bul onu kök diye döndürürdü; أَبَاحَ "ءباح", تَصَبَّرَ "تصبر" diye ayrı birer kök
# dosyası açılmış, bir fiilin çekimleri asıl kökünden koparılmıştı. Şimdi kök, aşağıdaki
# kalip_koku ile o fiilin kendi maddesinden, bulunamazsa bâbın vezninden çıkarılır.

ARG = re.compile(r'^\+?([^<]*)<([^>]*)>')
HEMZE = {'أ': 'ء', 'إ': 'ء', 'آ': 'ءا', 'ؤ': 'ء', 'ئ': 'ء'}
ILLET = {'ا': ('و', 'ي'), 'ى': ('و', 'ي')}


def harfle(s):
    """Harekeyi atar, hemzenin bütün yazılışlarını ء yapar."""
    return ''.join(HEMZE.get(c, c) for c in sade(s).replace('\u0640', ''))


def kalip_bilgisi(d):
    """Fiil çekimi maddesinin başlığından (fiil, bâb, ünlü) üçlüsünü verir; yoksa None."""
    for h in d.get('head_templates', []) or []:
        if h.get('name') == 'ar-verb form':
            m = ARG.match(h.get('args', {}).get('1') or '')
            if m:
                bab, _, unlu = m.group(2).split('.')[0].partition('/')
                return m.group(1), bab, unlu
    return None


def _acik(harfler):
    """ا ve ى yerine و ile ي ihtimallerinin hepsini dizer."""
    out = ['']
    for c in harfler:
        out = [o + x for o in out for x in ILLET.get(c, (c,))]
    return out


def kalip_adaylari(fiil, bab):
    """Mazi sîgasından bâbın veznine göre aday kökler: önce eki, sonra illeti çözer."""
    L, n, a = harfle(fiil), len(harfle(fiil)), []
    if bab == 'I':
        a = _acik(L + L[1]) if n == 2 else _acik(L) if n == 3 else []
    elif bab == 'II':
        a = _acik(L) if n == 3 else []
    elif bab == 'III':
        a = _acik(L[0] + L[2:]) if n == 4 and L[1] == 'ا' else _acik(L[0] + L[2] + L[2]) if n == 3 and L[1] == 'ا' else []
    elif bab in ('IV', 'VII', 'X'):
        on = {'IV': 'ء', 'VII': 'ان', 'X': 'است'}[bab]
        if L.startswith(on):
            R = L[len(on):]
            a = _acik(R) if len(R) == 3 else _acik(R + R[1]) if len(R) == 2 else []
    elif bab == 'V':
        a = _acik(L[1:]) if n == 4 and L[0] in 'تا' else []
    elif bab == 'VI':
        if n == 5 and L[0] in 'تا' and L[2] == 'ا':
            a = _acik(L[1] + L[3:])
        elif n == 4 and L[0] == 'ت' and L[2] == 'ا':
            a = _acik(L[1] + L[3] + L[3])
    elif bab == 'VIII' and L[:1] == 'ا':
        R = L[1:]
        if len(R) >= 3 and R[1] in 'تطد':
            son = R[2:] if len(R) > 3 else R[2:] + R[2:]
            a = _acik(R[0] + son) if len(son) == 2 else []
        if len(R) == 3 and R[0] == 'ت':
            a += _acik('و' + R[1:]) + _acik('ي' + R[1:]) + _acik('ء' + R[1:]) + _acik(R)
        elif len(R) == 3 and R[0] in 'ظضصطدذزث':
            a += _acik(R)
    elif bab == 'IX':
        a = _acik(L[1:]) if n == 4 and L[0] == 'ا' else []
    elif bab == 'XI':
        a = _acik(L[1:3] + L[4]) if n == 5 and L[0] == 'ا' and L[3] == 'ا' else []
    elif bab == 'XII':
        a = _acik(L[1:3] + L[5]) if n == 6 and L[0] == 'ا' and L[3] == 'و' else []
    elif bab == 'XIII':
        a = _acik(L[1:3] + L[4]) if n == 5 and L[0] == 'ا' and L[3] == 'و' else []
    elif bab == 'XIV':
        a = _acik(L[1:3] + L[4]) if n == 6 and L[0] == 'ا' and L[3] == 'ن' else []
    elif bab == 'Iq':
        a = _acik(L) if n == 4 else []
    elif bab == 'IIq':
        a = _acik(L[1:]) if n == 5 and L[0] == 'ت' else []
    elif bab == 'IIIq':
        a = _acik(L[1:3] + L[4:]) if n == 6 and L[0] == 'ا' and L[3] == 'ن' else []
    elif bab == 'IVq':
        a = _acik(L[1:]) if n == 5 and L[0] == 'ا' else []
    return list(dict.fromkeys(a))


def _yuzey_illeti(fiil, yuzeyler):
    """Birinci bâb ecvef ve nâkıs fiilde ortadaki veya sondaki illet harfini çekimlerden okur:
    يقول/يبيع (muzâri), دعوت/رميت (mazi birinci şahıs). Karar yoksa None."""
    L = harfle(fiil)
    if len(L) != 3:
        return None, None
    if L[1] == 'ا':
        v = any(len(x) == 4 and x[0] in 'يتنء' and x[1:] == L[0] + 'و' + L[2] for x in yuzeyler)
        y = any(len(x) == 4 and x[0] in 'يتنء' and x[1:] == L[0] + 'ي' + L[2] for x in yuzeyler)
        yer = 1
    elif L[2] in 'اى':
        v = any(x.startswith(L[0] + L[1] + 'وت') for x in yuzeyler)
        y = any(x.startswith(L[0] + L[1] + 'يت') for x in yuzeyler)
        yer = 2
    else:
        return None, None
    return (yer, 'و' if v else 'ي') if v != y else (None, None)


def cekim_bicimleri(d):
    """Fiil çekimi maddesinin başlığında sayılan harekeli çekimler: "# قُلْتُ (qultu) ..." satırları."""
    out = []
    for h in d.get('head_templates', []) or []:
        if h.get('name') == 'ar-verb form':
            ex = h.get('expansion') or ''
            out += re.findall(r'^# (\S+) \(', ex, re.M)
            if not out and ' • ' in ex:
                out.append(ex.split(' • ')[0].strip())
    return out


def tablo_bicimleri(d):
    """Kök kutusu olan fiil maddesinin çekim tablosundaki harekeli bütün biçimler."""
    return [f['form'] for f in d.get('forms', []) or []
            if f.get('form') and (f.get('source') == 'conjugation' or 'canonical' in (f.get('tags') or [])) and HAREKE.search(f['form'])]


def kalip_koku(fiil, bab, unlu, harekeli_asil, cekim_kok, asil_kok, yuzeyler, oncelik, siklik):
    """Bir fiil çekiminin kökünü bulur; (kök, yol, adaylar) döner, bulunamazsa (None, None, []).
    Yol "kalıp: belirsiz" ise adaylar aynı derecede uyan köklerdir; çağıran, aynı fiilin öteki
    çekimlerinde çoğunluğun düştüğü kökü seçebilir (belirsiz_sec).

    fiil, bab, unlu: kalip_bilgisi'nden. harekeli_asil: maddenin form_of ile gösterdiği harekeli
    asıl fiiller. cekim_kok: maddenin harekeli çekimlerini (cekim_bicimleri) kendi çekim tablosunda
    sayan, aynı mazi sîgasıyla yazılan kök kutulu fiillerin kökleri. asil_kok: {harekeli veya harekesiz asıl fiil: köklerin kümesi};
    Vikisözlük'te kök kutusu bulunan fiil maddelerinden kurulur. yuzeyler: aynı fiile ait bütün
    çekimlerin harekesiz yazılışları. oncelik: sırasıyla bakılacak bilinen kök kümeleri (Kur'ân,
    Vikisözlük kök kutusu, Mekâyîs, öteki lügatler). siklik: kökün Kur'ân'daki geçiş sayısı.

    Yollar: "kalıp: asıl madde" asıl fiilin kendi maddesinde kök yazılı; "kalıp: çekim tablosu"
    çekim, kökü yazılı bir fiilin çekim tablosunda geçiyor; "kalıp: vezin" kök bâbın vezninden tek
    olarak çıktı; "kalıp: belirsiz" madde birden çok köke uydu (meselâ قلت sayfası hem قُلْتُ'yu hem
    قِلْتُ'yu sayar); kök, Kur'ân'da en çok geçen aday olarak döner."""
    ks = set()
    for x in harekeli_asil:
        ks |= asil_kok.get(x, set())
    if len(ks) == 1:
        return next(iter(ks)), 'kalıp: asıl madde', list(ks)
    aday = kalip_adaylari(fiil, bab)
    if cekim_kok:
        havuz = (cekim_kok & (ks or set(aday))) if (ks or aday) else set(cekim_kok)
        if len(havuz) == 1:
            return next(iter(havuz)), 'kalıp: çekim tablosu', list(havuz)
        if len(havuz) > 1:
            return max(havuz, key=lambda x: (siklik.get(x, 0), x)), 'kalıp: belirsiz', sorted(havuz)
    ks2 = asil_kok.get(harfle(fiil), set())
    if len(ks2) == 1:
        return next(iter(ks2)), 'kalıp: asıl madde', list(ks2)
    bilinen = set().union(*oncelik) if oncelik else set()
    havuz = [x for x in aday if x in (ks or ks2)] or [x for x in aday if x in bilinen] or aday
    if len(havuz) == 1:
        return havuz[0], 'kalıp: vezin', havuz
    if not havuz:
        return None, None, []
    if bab == 'I' and unlu:
        son = unlu.split('~')[-1]
        sec = [x for x in havuz if 'و' in x[1:]] if son == 'u' else [x for x in havuz if 'ي' in x[1:] and 'و' not in x[1:]] if son == 'i' else []
        if len(sec) == 1:
            return sec[0], 'kalıp: vezin', sec
    if bab == 'I':
        yer, harf = _yuzey_illeti(fiil, yuzeyler)
        if yer is not None:
            sec = [x for x in havuz if x[yer] == harf]
            if len(sec) == 1:
                return sec[0], 'kalıp: vezin', sec
    for kume in oncelik:
        sec = [x for x in havuz if x in kume]
        if len(sec) == 1:
            return sec[0], 'kalıp: vezin', sec
        if len(sec) > 1:
            havuz = sec
            break
    return max(havuz, key=lambda x: (siklik.get(x, 0), x in bilinen, x)), 'kalıp: belirsiz', sorted(havuz)


def belirsiz_sec(adaylar, kardesler, siklik):
    """Belirsiz kalan çekime, aynı fiilin tek köke inen çekimlerinde (kardesler: Counter) en çok
    düşen adayı verir; eşitlikte Kur'ân'da en çok geçeni."""
    return max(adaylar, key=lambda x: (kardesler.get(x, 0), siklik.get(x, 0), x))


def kelimeler(liste):
    c = []
    for x in liste or []:
        if isinstance(x, dict):
            w = x.get('word') or x.get('roman') or ''
            if w:
                c.append(w)
        elif isinstance(x, str):
            c.append(x)
    return c


def siki(d):
    r = {'w': d['word'], 'u': sade(d['word']), 'p': d['pos']}
    if d.get('etymology_number'):
        r['n'] = d['etymology_number']
    ht = d.get('head_templates') or []
    if ht:
        r['h'] = ht[0].get('name', '')
        ex = ht[0].get('expansion', '')
        if ex:
            r['e'] = ex[:400]
    et = d.get('etymology_text')
    if et:
        r['t'] = et
    sab = []
    for t in d.get('etymology_templates', []) or []:
        if t.get('name') == 'ety':
            continue
        ex = (t.get('expansion') or '')[:200]
        sab.append([t.get('name', ''), ex])
    if sab:
        r['s'] = sab
    gl = []
    etk = set()
    fo = []
    for s in d.get('senses', []):
        for g in s.get('glosses', []) or []:
            gl.append(g)
        etk.update(s.get('tags', []) or [])
        for f in s.get('form_of', []) or []:
            if isinstance(f, dict) and f.get('word'):
                fo.append(f['word'])
        for k in ('synonyms', 'antonyms'):
            if s.get(k):
                r.setdefault(k, []).extend(kelimeler(s[k]))
    if gl:
        r['g'] = gl
    if etk:
        r['tag'] = sorted(etk)
    if fo:
        r['fo'] = fo
    rom = [f['form'] for f in d.get('forms', []) or [] if 'romanization' in (f.get('tags') or [])]
    if rom:
        r['r'] = rom[:3]
    snd = []
    for x in d.get('sounds', []) or []:
        if x.get('ipa'):
            snd.append(x['ipa'])
    if snd:
        r['ipa'] = snd[:3]
    for k, a in (('descendants', 'ds'), ('derived', 'dr'), ('related', 'rl'), ('coordinate_terms', 'ct'), ('hypernyms', 'hy'), ('hyponyms', 'ho')):
        v = d.get(k)
        if v:
            r[a] = [[x.get('lang_code', ''), x.get('word', ''), x.get('roman', '')] if k == 'descendants' else (x.get('word', '') if isinstance(x, dict) else x) for x in v if isinstance(x, (dict, str))]
    el = d.get('etymology_links')
    if el:
        r['el'] = el
    if d.get('wikipedia'):
        r['wp'] = d['wikipedia']
    return r
