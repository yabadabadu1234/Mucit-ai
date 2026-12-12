"""Sayfa kaydını (veritabani/cilt_N/sayfa_NNNN.json) tek PDF'e derler: kitap sayfası resmi + düzeltmeler + âlim ve talebe suâl/cevapları.
Kullanım: derle.py <sayfa.json>   |   derle.py --izle   (yeni biten sayfa gelince derler ve 'HAZIR <pdf>' satırı basar)"""
import glob, html, json, os, pathlib, sys, time, base64

HERE = pathlib.Path(__file__).resolve().parent
CIKTI = HERE / 'derleme'
E = html.escape

CSS = '''
@page{size:A4;margin:12mm}
body{font-family:"DejaVu Sans",sans-serif;font-size:9.4pt;color:#1c2330;line-height:1.38}
h1{font-size:15pt;color:#1c355e;border-bottom:.5mm solid #1c355e;padding-bottom:2mm;margin:0 0 3mm}
h2{font-size:11pt;margin:5mm 0 2mm;padding:1.2mm 2.4mm;border-left:1.4mm solid #8a3a1c;background:#f4ecdf;color:#5a2410}
h2.a{border-left-color:#1c355e;background:#e8eef8;color:#1c355e}
.dz{background:#eef6ee;border-left:1.4mm solid #2c6b3a;padding:1.6mm 2.6mm;margin:2mm 0;font-size:9pt}
.s{border:.2mm solid #d0d6e2;border-radius:1.2mm;padding:1.8mm 2.6mm;margin:0 0 2.2mm;break-inside:avoid}
.s .no{font-weight:700;color:#8a3a1c}.s .b{color:#1c355e;font-weight:700}
.s .q{margin:.8mm 0 1mm;font-weight:600}.s .c{margin:0;text-align:justify}
.m{font-size:7.8pt;color:#6a7384;margin-top:1mm}
img.sy{width:100%;border:.2mm solid #c6cde0}
.ar{font-family:Amiri,serif;font-size:1.12em}
'''


def img_b64(p):
    return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()


def derle(js):
    js = pathlib.Path(js)
    d = json.load(open(js, encoding='utf-8'))
    cilt, sayfa = d.get('cilt'), d.get('sayfa')
    png = js.parent / '_sayfa' / (js.stem + '.png')
    o = ['<h1>Cilt %s · Sayfa %s — Sual ve Cevap Kaydı</h1>' % (cilt, sayfa)]
    if png.exists():
        o.append('<h2 class="a">Kitabın bu sayfası</h2><img class="sy" src="%s">' % img_b64(png))
        o.append('<div style="page-break-after:always"></div>')
    td = d.get('tespit_duzeltmeler') or []
    if td:
        o.append('<h2>Tespit edilip düzeltilen hatalar</h2>')
        for x in td:
            if isinstance(x, dict):
                o.append('<div class="dz"><b>Hata:</b> %s<br><b>Düzeltme:</b> %s%s</div>' % (E(str(x.get('hata', ''))), E(str(x.get('duzeltme', ''))), (' <span class="m">(%s)</span>' % E(str(x['dosya']))) if x.get('dosya') else ''))
            else:
                o.append('<div class="dz">%s</div>' % E(str(x)))
    S = d.get('sualler') or []
    for tur, ad, kls in (('alim', 'Âlim suâlleri · ileri ilişki tahlili', 'a'), ('talebe', 'Meraklı talebe suâlleri', '')):
        L = [s for s in S if (s.get('tur') or '').replace('â', 'a') == tur]
        if not L:
            continue
        o.append('<h2 class="%s">%s (%d)</h2>' % (kls, ad, len(L)))
        for s in L:
            o.append('<div class="s"><span class="no">S%s</span> <span class="b">%s</span><div class="q">%s</div><p class="c">%s</p><div class="m">%s%s</div></div>' % (
                E(str(s.get('no', ''))), E(str(s.get('baslik', ''))), E(str(s.get('sual', ''))), E(str(s.get('cevap') or '')),
                E(str(s.get('cevap_turu', ''))), (' · ' + E(str(s['kaynak_durumu']))) if s.get('kaynak_durumu') else ''))
    rest = [s for s in S if (s.get('tur') or '').replace('â', 'a') not in ('alim', 'talebe')]
    if rest:
        o.append('<h2>Diğer suâller (%d)</h2>' % len(rest))
        for s in rest:
            o.append('<div class="s"><span class="no">S%s</span> <div class="q">%s</div><p class="c">%s</p></div>' % (E(str(s.get('no', ''))), E(str(s.get('sual', ''))), E(str(s.get('cevap') or ''))))
    h = '<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(o))
    CIKTI.mkdir(exist_ok=True)
    ad = 'cilt_%s_sayfa_%04d' % (cilt, int(sayfa))
    hy = CIKTI / (ad + '.html')
    hy.write_text(h, encoding='utf-8')
    pdf = CIKTI / (ad + '.pdf')
    from playwright.sync_api import sync_playwright
    C = sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome'))[-1]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=C)
        g = b.new_page()
        g.goto(hy.as_uri(), wait_until='load')
        g.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
        b.close()
    return pdf


def izle():
    gorulen = {str(x): os.path.getmtime(x) for x in glob.glob(str(HERE / 'veritabani' / 'cilt_*' / 'sayfa_*.json'))}
    teslim = set(gorulen)
    bekle = {}
    while True:
        for f in glob.glob(str(HERE / 'veritabani' / 'cilt_*' / 'sayfa_*.json')):
            if f in teslim:
                continue
            mt = os.path.getmtime(f)
            if bekle.get(f) != mt:
                bekle[f] = mt
                continue
            try:
                d = json.load(open(f, encoding='utf-8'))
                if not (d.get('sualler') or []):
                    continue
                pdf = derle(f)
            except Exception as e:
                continue
            teslim.add(f)
            print('HAZIR', pdf, flush=True)
        time.sleep(20)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == '--izle':
        izle()
    else:
        print(derle(sys.argv[1]))
