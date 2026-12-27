import sys, os, subprocess, json, hashlib

import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(Y.APACIK_KITAP, 'cilt_%d.pdf')


def hazirla(cilt, sayfa):
    pdf = PDF % cilt
    hedef = os.path.join(HERE, 'veritabani', 'cilt_%d' % cilt, '_sayfa')
    os.makedirs(hedef, exist_ok=True)
    ad = 'sayfa_%04d' % sayfa
    subprocess.run(['pdftoppm', '-r', '90', '-f', str(sayfa), '-l', str(sayfa), '-png', '-singlefile', pdf, os.path.join(hedef, ad)], check=True)
    t = subprocess.run(['pdftotext', '-f', str(sayfa), '-l', str(sayfa), '-layout', pdf, '-'], capture_output=True, text=True).stdout
    open(os.path.join(hedef, ad + '.txt'), 'w', encoding='utf-8').write(t)
    print(os.path.join(hedef, ad + '.png'))
    print(os.path.join(hedef, ad + '.txt'))
    print('baslik:', next((x.strip() for x in t.splitlines() if x.strip()), ''))


if __name__ == '__main__':
    hazirla(int(sys.argv[1]), int(sys.argv[2]))
