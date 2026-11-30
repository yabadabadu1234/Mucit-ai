import json, glob, os, sys, zipfile

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'kelime_kaydi', 'kuranda_var', 'kokler')
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lugat_verisi')
README = '# Tamamlanacak veriler\n\nHer dosya bir kökün işaretlenecek öğelerini taşır. `ogeler[].metin` usule göre `✅...✅` ve `❌...❌` ile işaretlenir; başka alan değişmez. `adres` öğenin kök dosyasındaki yeridir.\nDoğrulama: işaretler kaldırılınca `metin` ham metinle karakter karakter aynı olmalıdır.\nUsul: Kok_Ayiklama_Ve_Isaretleme_Usulu.md\n'


def yap(ad, uret):
    z = zipfile.ZipFile(os.path.join(O, ad), 'w', zipfile.ZIP_DEFLATED)
    n = k = 0
    for f in sorted(glob.glob(R + '/*.json')):
        d = json.load(open(f, encoding='utf-8'))
        og = []
        uret(d, og)
        if og:
            kok = os.path.basename(f)[:-5]
            z.writestr('kokler/kuranda_var/%s.json' % kok, json.dumps({'kok': kok, 'dizin': 'kuranda_var', 'ogeler': og}, ensure_ascii=False, indent=1))
            n += len(og)
            k += 1
    z.writestr('README.md', README)
    z.close()
    print(ad, k, n)


def digerleri(d, og):
    for e in ('Luggat', 'Kubbealtı Lügati'):
        for i, m in enumerate((d.get('lugat') or {}).get(e) or []):
            b = m.get('madde', '')
            if 'manalar' in m:
                if m.get('koken'):
                    og.append({'adres': 'lugat.%s[%d].koken' % (e, i), 'sozluk': e, 'baglam': b, 'metin': m['koken']})
                for j, mn in enumerate(m['manalar']):
                    if mn.get('tanim'):
                        og.append({'adres': 'lugat.%s[%d].manalar[%d].tanim' % (e, i, j), 'sozluk': e, 'baglam': b, 'metin': mn['tanim']})
            elif m.get('metin'):
                og.append({'adres': 'lugat.%s[%d].metin' % (e, i), 'sozluk': e, 'baglam': b, 'metin': m['metin']})
    ea = d.get('etymarab') or {}
    if ea.get('kok_maddesi') and not ea.get('yer_tutucu'):
        og.append({'adres': 'etymarab.kok_maddesi', 'sozluk': 'EtymArab', 'baglam': '', 'metin': ea['kok_maddesi']})


def kamus_vankulu(d, og):
    for e in ('Kamus', 'Vankulu'):
        for i, m in enumerate((d.get('lugat') or {}).get(e) or []):
            if 'manalar' not in m and m.get('metin'):
                og.append({'adres': 'lugat.%s[%d].metin' % (e, i), 'sozluk': e, 'baglam': m.get('madde', ''), 'metin': m['metin']})


if __name__ == '__main__':
    yap('tamamlanacak_digerleri.zip', digerleri)
    yap('tamamlanacak_kamus_vankulu_duz_metin.zip', kamus_vankulu)
