import collections
from pathlib import Path

import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
KOK = Y.KH
MORFOLOJI = Y.VERI_HARICI / "eyupipler" / "quran-morphology.txt"


def ayetler():
    sonuc = collections.OrderedDict()
    for satir in open(MORFOLOJI, encoding="utf-8"):
        p = satir.rstrip("\n").split("\t")
        if len(p) < 2:
            continue
        s, a, k, _ = p[0].split(":")
        sonuc.setdefault((int(s), int(a)), collections.OrderedDict()).setdefault(int(k), []).append(p[1])
    return collections.OrderedDict((ref, ["".join(v) for v in kel.values()]) for ref, kel in sonuc.items())


def sureler():
    d = collections.OrderedDict()
    for (s, a), kel in ayetler().items():
        d.setdefault(s, []).append((a, kel))
    return d
