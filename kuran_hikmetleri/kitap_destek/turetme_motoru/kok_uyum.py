import re

TASHKIL = re.compile('[ً-ٰٟـ]')
HEMZE = set('اأإآءؤئٱ')
ZAYIF = set('وياىؤئ') | HEMZE
BIR = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي'}
AR = re.compile('[؀-ۿ]+')


def norm(s):
    s = TASHKIL.sub('', s)
    return ''.join(BIR.get(c, c) for c in s)


def baslik_kelimeleri(metin):
    ilk = re.split(r'[\[(]', metin, 1)[0]
    return [w for w in AR.findall(ilk)]


def kelime_uyar(kok, kelime):
    r = norm(kok)
    w = norm(kelime)
    if w.startswith('ال') and len(w) > 3:
        w = w[2:]
    guclu = []
    for c in r:
        if c not in ZAYIF and (not guclu or guclu[-1] != c):
            guclu.append(c)
    i = 0
    for c in w:
        if i < len(guclu) and c == guclu[i]:
            i += 1
    if i < len(guclu):
        return False
    if r[0] in HEMZE and not any(c in HEMZE or c == 'ا' for c in w):
        return False
    return True


def kok_uyar(kok, metin):
    ws = baslik_kelimeleri(metin)
    return any(kelime_uyar(kok, w) for w in ws) if ws else None
