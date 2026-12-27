import json, sys, time
import numpy as np
from scipy.optimize import minimize
from gercek_bfs import sonuc

def sm(x):
    e = np.exp(x - x.max()); return e / e.sum()

def kur(bas, sure):
    n0 = len(bas)
    boy = [n0 + i for i in range(sure)]
    return boy, sum(2*b + 4 for b in boy)

def ileri(theta, bas, sure, sinir):
    boy, _ = kur(bas, sure)
    v = list(map(float, bas)); k = 0; sec = []
    for i in range(sure):
        n = boy[i]
        a = sm(theta[k:k+n]); k += n
        b = sm(theta[k:k+n]); k += n
        o = sm(theta[k:k+4]); k += 4
        l = float(a @ np.array(v)); r = float(b @ np.array(v))
        rs = max(abs(r), 1e-3) * (1 if r >= 0 else -1)
        val = o[0]*(l+r) + o[1]*(l-r) + o[2]*(l*r) + o[3]*(l/rs)
        v.append(val); sec.append((a, b, o))
    return np.array(v), sec

def kayip(theta, bas, sure, sinir, hedef, tau):
    v, _ = ileri(theta, bas, sure, sinir)
    L = 0.0
    for t in hedef:
        d = (v - t)**2 / (t*t)
        m = d.min()
        L += m - tau*np.log(np.exp(-(d-m)/tau).sum())   # yumuşak-min
    return L

def ayrik(theta, bas, sure, sinir, hedef):
    boy, _ = kur(bas, sure)
    d = list(bas); k = 0; ok_mass = []
    for i in range(sure):
        n = boy[i]
        a = theta[k:k+n]; k += n
        b = theta[k:k+n]; k += n
        o = theta[k:k+4]; k += 4
        pa, pb, po = sm(a), sm(b), sm(o)
        ok_mass += [pa.max(), pb.max(), po.max()]
        x = d[int(np.argmax(a))]; y = d[int(np.argmax(b))]
        r = sonuc(sinir, int(np.argmax(o)), x, y)
        if r is None: return False, float(np.mean(ok_mass))
        d.append(r)
    return all(t in d for t in hedef), float(np.mean(ok_mass))

if __name__ == "__main__":
    yeni = json.load(open('yeni10.json'))
    rng = np.random.default_rng(1)
    for gt, sinir, oda, bas, hedef in yeni:
        for sure in (gt, gt + 2):
            _, nth = kur(bas, sure)
            ok = 0; mass = []; t0 = time.time(); N = 25
            for _ in range(N):
                th = rng.normal(0, 1, nth)
                best = None
                for tau in (0.5, 0.1, 0.02):
                    r = minimize(kayip, th, args=(bas, sure, sinir, hedef, tau), method="L-BFGS-B", options={"maxiter": 150})
                    th = r.x
                s, m = ayrik(th, bas, sure, sinir, hedef)
                ok += s; mass.append(m)
            print(f"sinir {sinir} oda {oda} bas {bas} hedef {hedef} gercek {gt} sure {sure}: {ok}/{N} dogru, kose_kutlesi {np.mean(mass):.2f}, {time.time()-t0:.0f}s", flush=True)
