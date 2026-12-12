import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import json, glob, re, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kok_sadelestir as KS

K = os.path.join(Y.KELIME_KAYDI, 'kuranda_var', 'kokler') + '/'
AC = set('([“«‘„')
KAP = set(')]”»’:;,')
BAGLAC = re.compile(r'(?:^|\s)(?:ve|ile|ki|veya|ya|için|gibi|ise|ama|fakat|lâkin|ancak|nitekim|zîrâ|çünkü|de|da|Ve|Ki|İle)\s*$')
HEADER = re.compile(r'^\s*(?:Kütüphaneye\s+[Dd]ön\w*|Back to library)[\s\S]*?(?:[“"\'‘]\s*(?:kök|root)\s*[”"\'’]\s*|(?=▪))')
KUNYE = re.compile(r'BP\s*[–-]\s*•\s*HDAL\s*•\s*©\s*SG\s*\|[^√▪]*')
SABLON = re.compile(r'▪[^▪‘\'’“"]{0,60}?_\s?\d+\s*[‘\'’“"]\s*\.\.\.\s*[’\'”"]\s*↗\s*(?:\.\.\.)?\s*')
SEKME = re.compile(r'(?:Kaynaklar|Sources)\s*;\s*(?:meta|üst).{0,160}?;\s*$', re.S)
DOLGU = re.compile(r'▪\s*…\s*[–\-.\s]*(?=(?:Kaynaklar|Sources)|$)')


def maske(m):
    ch = []
    mk = []
    d = None
    for c in m:
        if c in '✅❌':
            d = c if d is None else None
        else:
            ch.append(c)
            mk.append(d == '✅')
    return ''.join(ch), mk


def seri(ham, mk):
    o = []
    onceki = None
    for c, x in zip(ham, mk):
        if x != onceki:
            if onceki is not None:
                o.append('✅' if onceki else '❌')
            o.append('✅' if x else '❌')
            onceki = x
        o.append(c)
    if onceki is not None:
        o.append('✅' if onceki else '❌')
    return ''.join(o)


def runlar(mk):
    r = []
    i = 0
    while i < len(mk):
        j = i
        while j < len(mk) and mk[j] == mk[i]:
            j += 1
        r.append((mk[i], i, j))
        i = j
    return r


def kapat(mk, a, b):
    for i in range(a, b):
        mk[i] = False


def etym(ham, mk):
    for rx in (HEADER, KUNYE, SABLON, SEKME, DOLGU):
        for m in rx.finditer(ham):
            kapat(mk, m.start(), m.end())


def ayrac(ham, mk):
    degisti = False
    R = runlar(mk)
    for n, (x, a, b) in enumerate(R):
        if not x:
            continue
        sonra_kapali = n + 1 < len(R)
        onceki_kapali = n > 0
        if sonra_kapali:
            i = b
            while i > a and ham[i - 1].isspace():
                i -= 1
            if i > a and ham[i - 1] in AC:
                kapat(mk, i - 1, b); degisti = True
        if onceki_kapali:
            i = a
            while i < b:
                while i < b and ham[i].isspace():
                    i += 1
                if i < b and ham[i] in KAP:
                    i += 1
                    continue
                break
            if i > a and any(not ham[k].isspace() for k in range(a, i)):
                kapat(mk, a, i); degisti = True
        t = ham[a:b]
        if mk[a] and t.strip() and not re.search(r'[^\W_]', t):
            kapat(mk, a, b); degisti = True
    return degisti


def baglac(ham, mk):
    degisti = False
    R = runlar(mk)
    for n, (x, a, b) in enumerate(R):
        if x and n + 1 < len(R):
            s = ham[a:b]
            ms = BAGLAC.search(s.rstrip(' ,;'))
            while ms and mk[a:b].count(True) > 0:
                w0 = ms.start() + len(s.rstrip(' ,;')[:ms.start()]) * 0
                st = a + ms.start()
                kapat(mk, st, b); degisti = True
                s = ham[a:st]
                b = st
                ms = BAGLAC.search(s.rstrip(' ,;'))
    return degisti


SADE_BAGLAC = re.compile(r'^(?:\s*(?:ve|Ve|ile|ki|veya|ya|ise|de|da|gibi)[\s,;:]*)+$')


def yalniz_baglac(ham, mk):
    degisti = False
    R = runlar(mk)
    for n, (x, a, b) in enumerate(R):
        if x and len(R) > 1 and SADE_BAGLAC.match(ham[a:b]):
            kapat(mk, a, b); degisti = True
    return degisti


def artik(ham, mk):
    degisti = False
    for m in re.finditer(r'\(\s*\)|\[\s*\]', ham):
        if all(mk[i] or ham[i].isspace() for i in range(m.start(), m.end())):
            kapat(mk, m.start(), m.end()); degisti = True
    gor = [i for i in range(len(ham)) if mk[i] and not ham[i].isspace()]
    for p in range(len(gor) - 1):
        i, j = gor[p], gor[p + 1]
        if ham[i] in ',;:.' and ham[j] in ',;:.' and any(not mk[k] for k in range(i + 1, j)):
            kapat(mk, j, j + 1); degisti = True
        elif ham[i] in '([' and ham[j] in ')]' and any(not mk[k] for k in range(i + 1, j)):
            kapat(mk, i, i + 1); kapat(mk, j, j + 1); degisti = True
    return degisti


def duzelt(m, etymarab=False):
    ham, mk = maske(m)
    mk0 = list(mk)
    if etymarab:
        etym(ham, mk)
    for _ in range(6):
        d = ayrac(ham, mk)
        d = baglac(ham, mk) or d
        d = yalniz_baglac(ham, mk) or d
        d = artik(ham, mk) or d
        if not d:
            break
    y = seri(ham, mk)
    assert y.replace('✅', '').replace('❌', '') == m.replace('✅', '').replace('❌', '')
    return y


def alanlar(d):
    for e, L in (d.get('lugat') or {}).items():
        for m in L:
            if 'manalar' in m:
                if m.get('koken'):
                    yield m, 'koken', False
                for mn in m['manalar']:
                    if mn.get('tanim'):
                        yield mn, 'tanim', False
            elif m.get('metin'):
                yield m, 'metin', False
    for m in d.get('mekayis') or []:
        for a in ('baslik_tr', 'metin_tr'):
            if m.get(a):
                yield m, a, False
    c = d.get('cebel')
    if c and c.get('mihveri_tr'):
        yield c, 'mihveri_tr', False
    ea = d.get('etymarab')
    if ea:
        for a in ('temiz', 'kok_maddesi_tr'):
            if ea.get(a):
                yield ea, a, True


def calis(yaz):
    say = collections.Counter()
    for f in sorted(glob.glob(K + '*.json')):
        d = json.load(open(f, encoding='utf-8'), object_pairs_hook=collections.OrderedDict)
        ch = False
        for kap, a, et in alanlar(d):
            v = kap[a]
            if '✅' not in v and '❌' not in v:
                continue
            y = duzelt(v, et)
            if y != v:
                kap[a] = y; ch = True; say['değişen alan'] += 1
            say['alan'] += 1
        if ch:
            say['kök'] += 1
            if yaz:
                open(f, 'w', encoding='utf-8').write(KS.okunur(d) + '\n')
    return say


if __name__ == '__main__':
    print(dict(calis('--yaz' in sys.argv)))
