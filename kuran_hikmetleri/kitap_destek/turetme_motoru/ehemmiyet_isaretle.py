import re

ARAPCA = '؀-ۿݐ-ݿﭐ-﷿ﹰ-﻿'
TERIM = r'(?:fethi|kesri|zamm|sükûn|vezn|fetehât|kesreteyn|zammeteyn|fethateyn|tahfîf|teşdîd|medd|mühmele|muceme|bâbından|bâbı|alâ-vezni|nûnun|kâfın|fânın|yânın|vâvın|hemzenin|hânın|gayn-ı)'
PAREN = re.compile(r'\((?:[^()]*?)' + TERIM + r'(?:[^()]*?)\)', re.S)
TARIF_SON = r'(?:fethiyle|kesriyle|zammıyla|sükûnuyla|teşdîdiyle|tahfîfiyle|meddiyle|fethateynle|zammeteynle|kesreteynle|fetehâtla|kesratla|zammâtla)'
TARIF = re.compile(r"(?:\S+(?:ın|in|un|ün)\s+)(?:(?:ve|fethi|kesri|zammı|sükûnu|evvelde|sânîde|\S+(?:ın|in|un|ün))\s+)*" + TARIF_SON + r"|\b" + TARIF_SON + r"\b", re.S)
VEZIN = re.compile(r"(?:\S+\s+)?(?:\[[^\]]*\]\s*)?(?:veznin(?:de|dedir)|vezni üzere|alâ-vezni|vezninde)\b", re.S)
BOS_ATIF = re.compile(r'(?:kifat|kefit|keft|kift|[\w’\']+)?\s*Masdardır, niteki zikr olundu\.?')
POLEMIK = re.compile(r'(?:Mütercim|Şârih|Muharrir) der ki.*?(?:\.(?=\s|$)|$)', re.S)
BEYDAVI = re.compile(r'(?:[Kk]âlel-Beydâvî|[Kk]âler-Râgıb|Kâle fil-Esâs|Kâle fi’l-Esâs|Kâlez-Zemahşerî):')
ISARET_FIIL = re.compile(r'(?:ve minhu |Ve minhu |ve minhul-hadîsu|Ve fil-hadîsi|ve fil-hadîsi|fil-meseli|minhu kavluhu taâlâ|Ve kâle taâlâ|Ve kâle Taâlâ|ve kâle taâlâ|yukâlu|tekûlu|Yukâlu|Tekûlu)\s*:?')
OZEL_ISIM = re.compile(r"(?:recül ismidir|recül adıdır|ricâl|sahâbî|feresinin ismidir|feres ismidir|kelb adıdır|hânende|nâm kasaba|kabîle|kabile|dağın adıdır|mevzî adıdır|üzüm ismidir|bir su adıdır|ismidir\b|adıdır\b)", re.S)
SIIR = re.compile(r"(?:Şâir|[A-ZÇĞİÖŞÜ][\wâîûÂÎÛ’'-]*(?:\s+b\.\s+[\wâîûÂÎÛ’'-]+)?)\s+şöyle demiştir:.*?(?:\)\.|\.(?=\s|$)|$)", re.S)
AR_KELIME = re.compile('[%s][%s‌‍ ]*[%s]|[%s]' % (ARAPCA, ARAPCA, ARAPCA, ARAPCA))
AR_KOSU = re.compile('[%s0-9“”«»"(){}:،؟؛.,‌‍\\sً-ٟ]+' % ARAPCA)
TERIM_KOKEN = re.compile(TERIM + r'|vezn|bâb', re.S)


def mask_doldur(mask, a, b):
    for i in range(a, b):
        mask[i] = True


def koseli_icinde(metin):
    ic = [False] * len(metin)
    derinlik = 0
    for i, c in enumerate(metin):
        if c == '[':
            derinlik += 1
        ic[i] = derinlik > 0
        if c == ']' and derinlik:
            derinlik -= 1
    return ic


def arapca_kosu_sil(metin, mask, baslangic):
    m = AR_KOSU.match(metin, baslangic)
    if m:
        j = m.end()
        while j > baslangic and metin[j - 1] in ' \n':
            j -= 1
        mask_doldur(mask, baslangic, j)


def kamus_maske(metin, koken=False):
    mask = [False] * len(metin)
    if koken:
        if TERIM_KOKEN.search(metin) or '[' in metin:
            mask_doldur(mask, 0, len(metin))
        return mask
    for rx in (PAREN, TARIF, VEZIN, BOS_ATIF):
        for m in rx.finditer(metin):
            mask_doldur(mask, m.start(), m.end())
    for m in POLEMIK.finditer(metin):
        mask_doldur(mask, m.start(), m.end())
    for m in BEYDAVI.finditer(metin):
        mask_doldur(mask, m.start(), m.end())
        arapca_kosu_sil(metin, mask, m.end())
    for m in ISARET_FIIL.finditer(metin):
        mask_doldur(mask, m.start(), m.end())
        arapca_kosu_sil(metin, mask, m.end())
    ic = koseli_icinde(metin)
    for m in AR_KOSU.finditer(metin):
        a, b = m.start(), m.end()
        kelimeler = AR_KELIME.findall(metin[a:b])
        if len(kelimeler) >= 3 and not any(ic[a:b]):
            j = b
            while j > a and metin[j - 1] in ' \n':
                j -= 1
            mask_doldur(mask, a, j)
    for m in OZEL_ISIM.finditer(metin):
        a = m.start()
        while a > 0 and not (metin[a - 1] in '.;' and metin[a:a + 1] in ' \n'):
            a -= 1
        b = metin.find('.', m.end())
        b = len(metin) if b < 0 else b + 1
        mask_doldur(mask, a, b)
    return mask


def serh_maske(metin):
    mask = [False] * len(metin)
    for rx in (PAREN, TARIF, VEZIN, BOS_ATIF, POLEMIK, SIIR):
        for m in rx.finditer(metin):
            mask_doldur(mask, m.start(), m.end())
    for m in OZEL_ISIM.finditer(metin):
        a = m.start()
        while a > 0 and not (metin[a - 1] in '.;' and metin[a:a + 1] in ' \n'):
            a -= 1
        b = metin.find('.', m.end())
        b = len(metin) if b < 0 else b + 1
        mask_doldur(mask, a, b)
    return mask


def isaretle_maske(metin, mask):
    if not metin:
        return metin
    o = []
    onceki = None
    for c, x in zip(metin, mask):
        d = '❌' if x else '✅'
        if d != onceki:
            if onceki is not None:
                o.append(onceki)
            o.append(d)
            onceki = d
        o.append(c)
    o.append(onceki)
    return ''.join(o)


def isaretle(metin, tur):
    if tur == 'koken':
        return isaretle_maske(metin, kamus_maske(metin, True))
    if tur == 'kamus':
        return isaretle_maske(metin, kamus_maske(metin))
    return isaretle_maske(metin, serh_maske(metin))


def saf(metin):
    return (metin or '').replace('✅', '').replace('❌', '')


def ehemmiyetli(metin):
    if not metin or '✅' not in metin and '❌' not in metin:
        return metin
    parcalar = []
    durum = None
    tampon = []
    for c in metin:
        if c in '✅❌':
            if durum is None:
                durum = c
            else:
                if durum == '✅':
                    parcalar.append(''.join(tampon))
                tampon = []
                durum = None
        else:
            tampon.append(c)
    if durum == '✅':
        parcalar.append(''.join(tampon))
    return re.sub(r'\s+', ' ', ' '.join(x.strip() for x in parcalar if x.strip())).strip()
