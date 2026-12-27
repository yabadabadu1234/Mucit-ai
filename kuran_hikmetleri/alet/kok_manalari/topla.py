"""Kur'ân köklerinin esas manalarını kök dosyalarındaki sözlüklerden toplar (sebep yok, yalnız mana listesi).

Kullanım (kuran_hikmetleri/ içinden):
    python3 alet/kok_manalari/topla.py               # kök dosyalarından JSON'u ve okunur defteri yeniden kurar
    python3 alet/kok_manalari/topla.py --yalniz-md   # yalnız okunur defteri (.md) mevcut JSON'dan yazar
"""
import json, glob, re, pathlib
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y

# Kökün ilk harfine göre bâb adları (hece sırası; Unicode sırası da aynıdır)
HARF_ADI = {'ء': 'Hemze', 'ب': 'Bâ', 'ت': 'Tâ', 'ث': 'Sâ', 'ج': 'Cîm', 'ح': 'Hâ', 'خ': 'Hı', 'د': 'Dâl', 'ذ': 'Zâl',
            'ر': 'Râ', 'ز': 'Zâ', 'س': 'Sîn', 'ش': 'Şîn', 'ص': 'Sâd', 'ض': 'Dâd', 'ط': 'Tı', 'ظ': 'Zı', 'ع': 'Ayn',
            'غ': 'Gayn', 'ف': 'Fâ', 'ق': 'Kâf', 'ك': 'Kef', 'ل': 'Lâm', 'م': 'Mîm', 'ن': 'Nûn', 'ه': 'He', 'و': 'Vâv', 'ي': 'Yâ'}


def md_yaz(VT):
    """Okunur defteri yazar: başta harf fihristi, sonra her harf için bir bâb; kök satırları aynen."""
    harfler = []
    for k in VT:
        if k[0] not in harfler: harfler.append(k[0])
    sayi = {h: sum(1 for k in VT if k[0] == h) for h in harfler}
    md = ['# Kur\'ân köklerinin esas manaları', '', f'{len(VT)} kök. Her satır: kök: manaları. Kaynak: İbn Fâris\'in Mekâyîs\'i (asıllar önce), EtymArab, Cebel ve depodaki kök manaları; tercüme tercume/ klasöründedir.', '']
    md += ['## Harf fihristi', '', ' · '.join(f'[{h} {HARF_ADI.get(h, h)}](#harf-{i}) ({sayi[h]})' for i, h in enumerate(harfler, 1)), '']
    for i, h in enumerate(harfler, 1):
        md += [f'<a id="harf-{i}"></a>', f'## {h} · {HARF_ADI.get(h, h)} bâbı ({sayi[h]} kök)', '']
        for k, v in VT.items():
            if k[0] == h:
                md.append(f'**{k}**: ' + ' / '.join(v['esas_manalar']) + '  ')
        md.append('')
    (Y.KOK_ESAS / 'KOK_ESAS_MANALARI.md').write_text('\n'.join(md).rstrip('\n') + '\n', encoding='utf-8')


if '--yalniz-md' in _s.argv:
    md_yaz(json.loads((Y.KOK_ESAS / 'KOK_ESAS_MANALARI.json').read_text(encoding='utf-8')))
    raise SystemExit
HERE = pathlib.Path(__file__).resolve().parent
KOK = Y.KELIME_KAYDI / 'kuranda_var/kokler'
def parca(s):
    s = re.sub(r'\([^)]*\)', '', s)
    out = []
    for p in re.split(r'[;,/]| / ', s):
        p = p.strip(" .'\"")
        if ':' in p: p = p.split(':', 1)[1].strip()
        if p and p not in out and len(p) < 60: out.append(p)
    return out
def sade(x): return x.lower().translate(str.maketrans('âîûÂÎÛ', 'aiuaiu')).replace("'", '')
def ekle(L, x):
    x = x.strip()
    if not x: return
    var = {sade(p).strip() for y in L for p in y.split(',')}
    if all(sade(p).strip() in var for p in x.split(',')): return
    L.append(x)
def etym(m):
    t = (m.get('temiz') or m.get('kok_maddesi', '')) if isinstance(m, dict) else ''
    return [q.strip() for q in re.findall(r'‘([^’]+)’', t) if q.strip() and q.strip() != '…']
def mekayis_asil(L):
    for x in L or []:
        t = x.get('metin', '').replace('\n', ' ')
        m = re.match(r'[^.]*\.', t)
        if m: return m.group(0).strip()
    return ''
VT = {}
for f in sorted(glob.glob(str(KOK / '*.json'))):
    d = json.load(open(f, encoding='utf-8')); k = d['kok']
    tr = []
    for p in parca(d.get('anlam', '')): ekle(tr, p)
    for p in d.get('anlam_ihtimal', []) or []:
        for q in parca(p): ekle(tr, q)
    if d.get('anlam_eyup'):
        for q in parca(str(d['anlam_eyup'])): ekle(tr, q)
    en = []
    for q in etym(d.get('etymarab') or {}):
        for p in re.split(r';', q):
            ekle(en, p)
    VT[k] = {'turkce': tr, 'ingilizce_etymarab': en, 'mekayis_asil': mekayis_asil(d.get('mekayis')),
             'cebel_mihver': ((d.get('cebel') or {}).get('mihveri') or '').split('.')[0].strip()}
TER = {}
for f in sorted(Y.TERCUME.glob('*.json')): TER.update(json.loads(f.read_text(encoding='utf-8')))
for f in sorted(Y.TERCUME_EK.glob('*.json')):
    for k, L in json.loads(f.read_text(encoding='utf-8')).items(): TER.setdefault(k, []).extend(L)
for k, v in VT.items():
    L = []
    for x in TER.get(k, []): ekle(L, x)
    for x in v['turkce']:
        if not any(sade(x) in sade(y) for y in L): ekle(L, x)
    v['esas_manalar'] = L
VT = {k: {'esas_manalar': v['esas_manalar'], **v} for k, v in VT.items()}
(Y.KOK_ESAS / 'KOK_ESAS_MANALARI.json').write_text(json.dumps(VT, ensure_ascii=False, indent=1), encoding='utf-8')
md_yaz(VT)
import statistics
print(len(VT), 'esas ort', statistics.mean(len(v['esas_manalar']) for v in VT.values()), 'Türkçe ort', statistics.mean(len(v['turkce']) for v in VT.values()), 'Türkçesiz', sum(not v['turkce'] for v in VT.values()),
      'EtymArab dolu', sum(bool(v['ingilizce_etymarab']) for v in VT.values()), 'Mekâyîs', sum(bool(v['mekayis_asil']) for v in VT.values()))
for k in ['خلق', 'قطع', 'فرق', 'ضرب']: print(k, VT.get(k, {}).get('turkce'), VT.get(k, {}).get('ingilizce_etymarab')[:12] if VT.get(k) else '')
