import sys, os, json, re, time; sys.path.insert(0, os.path.dirname(__file__))
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
from madde import maddeler; from istemci import sor
MODEL = os.environ.get('TERCUME_MODEL', 'deepseek-v4.1-flash'); CIK = str(Y.AJAN_TERCUME); os.makedirs(CIK, exist_ok=True)
ISTEM = '''Sen klasik Arap lügatini Türkçeye çeviren bir mütercimsin. Sana verilen Arapça lügat metninin TAMAMINI Türkçeye çevir.
Kaideler:
- Bütün nesir cümleleri Türkçe olacak; Arapça cümle bırakmak yasaktır.
- Atlama, özetleme, yorum katma yok; her cümle, her râvi ve âlim adı, her izah sırasıyla çevrilir.
- Lügat kalıpları (meselâ نَفَاهُ يَنْفِيهِ نَفْيًا) Arapça harekeli bırakılabilir, fakat içinde bulundukları cümle Türkçe kurulur ve kalıbın yanına Latin harfli okunuşu ile manası yazılır. Râvi, âlim ve eser adları Türkçe harfle yazılır.
- Şiir beyitleri ve âyetler Arapça aynen bırakılır, ardından köşeli parantez içinde Türkçesi yazılır.
- Lügat terimlerinde yerleşmiş Osmanlıca karşılıklar kullanılır.
Yalnız tercümeyi yaz.'''
def parcala(t, n=5000):
    o, b = [], ''
    for s in re.split(r'(?<=[.\n:؛])', t):
        if len(b) + len(s) > n and b: o.append(b); b = ''
        b += s
    if b: o.append(b)
    return o
def isle(kok):
    yol = os.path.join(CIK, kok + '.json')
    D = json.load(open(yol)) if os.path.exists(yol) else {'kok': kok, 'model': MODEL, 'maddeler': []}
    M = maddeler(kok)
    if not D['maddeler']: D['maddeler'] = [{'eser': m['eser'], 'sayfa': m['sayfa'], 'parcalar': [[p, None] for p in parcala(m['metin'].replace('﴿', '').replace('﴾', ''))]} for m in M]
    for m in D['maddeler']:
        for p in m['parcalar']:
            if p[1] is None:
                p[1], _ = sor(MODEL, [{'role': 'system', 'content': ISTEM}, {'role': 'user', 'content': p[0]}], max_tokens=12000, devam=True)
                json.dump(D, open(yol + '.tmp', 'w'), ensure_ascii=False); os.replace(yol + '.tmp', yol)
    D['tamam'] = True; json.dump(D, open(yol, 'w'), ensure_ascii=False, indent=1)
    return sum(len(m['parcalar']) for m in D['maddeler'])
if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    K = sys.argv[1:] or sorted(f[:-5] for f in os.listdir(Y.KELIME_KAYDI / 'kuranda_var' / 'kokler') if f.endswith('.json'))
    def bitti(k):
        y = os.path.join(CIK, k + '.json')
        return os.path.exists(y) and json.load(open(y)).get('tamam')
    K = [k for k in K if not bitti(k)]
    def tek(k):
        t = time.time()
        try: print(k, isle(k), 'parça', round(time.time() - t), 's', flush=True)
        except Exception as e: print(k, 'HATA', e, flush=True)
    with ThreadPoolExecutor(int(os.environ.get('KOL', '5'))) as ex: list(ex.map(tek, K))
