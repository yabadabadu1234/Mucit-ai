import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
import sys, json, glob, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kok_sadelestir as KS

K = os.path.join(Y.KELIME_KAYDI) + '/'
A = K + 'yanlis_kok_arsivi/'
OD = collections.OrderedDict
dos = {}


def kok_yol(v):
    for dz in ('kuranda_var', 'kuranda_yok'):
        p = '%s%s/kokler/%s.json' % (K, dz, v)
        if os.path.exists(p) or p in dos:
            return p, dz
    return None, None


def yukle(p):
    if p not in dos:
        dos[p] = json.load(open(p, encoding='utf-8'), object_pairs_hook=OD)
    return dos[p]


def liste(p, eser):
    d = yukle(p)
    return d.get('lugat', {}).get(eser, [])


_IND = None


def genel_indeks():
    global _IND
    if _IND is None:
        _IND = collections.defaultdict(list)
        for ph in glob.glob(K + '*/kokler/*.json'):
            d = json.load(open(ph, encoding='utf-8'))
            for e, L in (d.get('lugat') or {}).items():
                for i, m in enumerate(L):
                    if m.get('metin') and 'manalar' not in m:
                        _IND[(e, m['metin'])].append((ph, (e, i)))
    return _IND


def calis(zipdizin, yaz):
    say = collections.Counter()
    hata = []
    kz = K + 'kuranda_yok/koksuz.json'
    koksuz = yukle(kz)
    kub = koksuz['kaynaklar'].setdefault('kubbealti_arapca_kokenli_olmayan', [])
    yok_lis = koksuz['kaynaklar'].setdefault('kamus_vankulu_koke_ait_olmayan', [])
    arsiv = {}
    for f in glob.glob(A + '*.json'):
        if not os.path.basename(f).startswith('_'):
            a = json.load(open(f, encoding='utf-8'))
            arsiv[a['kok']] = (f, a)
    for f in sorted(glob.glob(zipdizin + '/maddeler/*/*.json')):
        p = json.load(open(f, encoding='utf-8'))
        grup = p['grup']
        for o in p['ogeler']:
            v = o['dogru_kok'].strip()
            eser, metin = o['sozluk'], o['metin']
            src = None
            if grup in ('kuranda_var', 'kuranda_yok'):
                ph = '%s%s/kokler/%s.json' % (K, grup, p['dosya'])
                L = liste(ph, eser) if os.path.exists(ph) else []
                for i, m in enumerate(L):
                    if m.get('metin') == metin:
                        src = ('kok', ph, L, i); break
            if src is None:
                for kk, (af, a) in arsiv.items():
                    for i, x in enumerate(a['maddeler']):
                        if x['eser'] == eser and x['madde'].get('metin') == metin:
                            src = ('arsiv', af, a['maddeler'], i); break
                    if src: break
            if src is None:
                for i, x in enumerate(kub):
                    if x['madde'].get('metin') == metin and x['eser'] == eser:
                        src = ('kub', kz, kub, i); break
            if src is None:
                for i, x in enumerate(yok_lis):
                    if x['madde'].get('metin') == metin and x['eser'] == eser:
                        src = ('yok', kz, yok_lis, i); break
            if src is None:
                for ph, (ee, ii) in genel_indeks().get((eser, metin), []):
                    L = liste(ph, ee)
                    if ii < len(L) and L[ii].get('metin') == metin:
                        src = ('kok', ph, L, ii); break
            if not v:
                hata.append((f, o['no'], 'dogru_kok boş')); say['boş'] += 1; continue
            if v == 'yok':
                if src and src[0] in ('kok', 'arsiv'):
                    m = src[2][src[3]]
                    madde = m if src[0] == 'kok' else m['madde']
                    (kub if eser == 'Kubbealtı Lügati' else yok_lis).append({'onceki_kok': p['dosya'], 'eser': eser, 'sebep': 'arkadaş: dogru_kok yok', 'madde': madde})
                    src[2].pop(src[3]); say['yok→koksuz'] += 1
                else:
                    say['yok (zaten köksüz)'] += 1
                continue
            tp, tdz = kok_yol(v)
            if src and src[0] == 'kok' and src[1] == tp:
                say['aynı yerde'] += 1; continue
            if src is None:
                # hedefte zaten var mı
                if tp and any(m.get('metin') == metin for m in liste(tp, eser)):
                    say['hedefte zaten var'] += 1; continue
                hata.append((f, o['no'], 'madde bulunamadı')); say['bulunamadı'] += 1; continue
            m = src[2][src[3]]
            madde = m if src[0] == 'kok' else m['madde']
            if tp is None:
                tp = '%skuranda_yok/kokler/%s.json' % (K, v)
                dos[tp] = OD([('kok', v), ('tur', 'isim'), ('tur_guven', 'yok'), ('tur_dayanak', ['kök dosyası arkadaş eşleştirmesiyle açıldı'])])
                say['yeni kök dosyası'] += 1
            y = OD((k, w) for k, w in madde.items() if k != 'kelime')
            y['eslesme'] = 'başlığa bakılarak elle doğru köke yerleştirildi'
            d = yukle(tp)
            d.setdefault('lugat', OD()).setdefault(eser, []).append(y)
            src[2].pop(src[3]); say['taşındı'] += 1
    if yaz:
        for pth, d in dos.items():
            if pth.endswith('koksuz.json'):
                open(pth, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
            elif '/kokler/' in pth:
                open(pth, 'w', encoding='utf-8').write(KS.okunur(d) + '\n')
        for kk, (af, a) in arsiv.items():
            if a['maddeler']:
                json.dump(a, open(af, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            else:
                os.remove(af)
    return say, hata


if __name__ == '__main__':
    s, h = calis(sys.argv[1], '--yaz' in sys.argv)
    print(dict(s)); print(len(h), h[:5])
