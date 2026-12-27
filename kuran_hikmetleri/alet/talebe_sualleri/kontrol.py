"""Claude'un kontrolü: ilerleme sayısı ve rastgele bir biten sayfanın özeti."""
import glob, json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
fs = sorted(glob.glob(os.path.join(HERE, 'veritabani', 'cilt_*', 'sayfa_*.json')))
by = {}
for f in fs:
    by.setdefault(os.path.basename(os.path.dirname(f)), []).append(f)
for c, L in by.items():
    print(c, len(L), 'sayfa dosyası')
if fs:
    f = random.choice([x for x in fs if 'cilt_1/sayfa_00' not in x or True])
    d = json.load(open(f, encoding='utf-8'))
    S = d.get('sualler', [])
    print('RASTGELE:', os.path.relpath(f, HERE), '| suâl:', len(S), 'talebe:', sum(1 for s in S if s.get('tur') == 'talebe'), 'âlim:', sum(1 for s in S if s.get('tur') == 'alim' or s.get('tur') == 'âlim'), 'cevapsız:', sum(1 for s in S if not s.get('cevap')))
    for s in random.sample(S, min(3, len(S))):
        print('-', s.get('tur'), '|', (s.get('sual') or '')[:200]); print('  =>', (s.get('cevap') or '')[:400])
