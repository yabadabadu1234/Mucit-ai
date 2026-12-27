import numpy as np
from scipy.optimize import minimize
from dual_gevsetme import kur, kayip, ayrik
rng = np.random.default_rng(3)
for bas, hedef, sure, ad in (([1],[2],1,"1 adim"), ([1],[4],2,"2 adim"), ([1],[8],3,"3 adim"), ([1],[11],4,"4 adim"), ([1],[19],5,"5 adim tek hedef"), ([1],[6,11],5,"iki hedef 5")):
    _, nth = kur(bas, sure); ok = 0; N = 50
    for _ in range(N):
        th = rng.normal(0, 1, nth)
        for tau in (0.5, 0.1, 0.02):
            th = minimize(kayip, th, args=(bas, sure, 60, hedef, tau), method="L-BFGS-B", options={"maxiter": 150}).x
        ok += ayrik(th, bas, sure, 60, hedef)[0]
    print(ad, bas, hedef, "sure", sure, f"{ok}/{N}", flush=True)
