import math, itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.patches import Rectangle

plt.rcParams["font.family"] = "DejaVu Sans"
MAVI, TURUNCU, YESIL, MOR, KIRMIZI, GRI = "#2b6cb0", "#dd6b20", "#2f855a", "#6b46c1", "#c53030", "#718096"

def silindir(ax, eksen, merkez, uzun, yaricap, renk):
    t = np.linspace(0, 2 * np.pi, 32); u = np.linspace(-uzun / 2, uzun / 2, 2)
    T, U = np.meshgrid(t, u)
    a, b = yaricap * np.cos(T), yaricap * np.sin(T)
    if eksen == "x": X, Y, Z = U + merkez[0], a + merkez[1], b + merkez[2]
    elif eksen == "y": X, Y, Z = a + merkez[0], U + merkez[1], b + merkez[2]
    else: X, Y, Z = a + merkez[0], b + merkez[1], U + merkez[2]
    ax.plot_surface(X, Y, Z, color=renk, alpha=0.28, linewidth=0, shade=True)

def kure(ax, c, r, renk, alpha=0.13):
    u, v = np.mgrid[0:2 * np.pi:24j, 0:np.pi:14j]
    ax.plot_surface(c[0] + r * np.cos(u) * np.sin(v), c[1] + r * np.sin(u) * np.sin(v), c[2] + r * np.cos(v), color=renk, alpha=alpha, linewidth=0)

def ic_eksenler(ax, c, r, yonler, renk, etiket=None):
    for i, d in enumerate(yonler):
        d = np.array(d, float); d = d / np.linalg.norm(d) * r * 0.95
        ax.plot([c[0] - d[0], c[0] + d[0]], [c[1] - d[1], c[1] + d[1]], [c[2] - d[2], c[2] + d[2]], color=renk, lw=1.6)
        if etiket: ax.text(c[0] + d[0] * 1.1, c[1] + d[1] * 1.1, c[2] + d[2] * 1.1, etiket[i], fontsize=8, color=renk, ha="center")

fig = plt.figure(figsize=(24, 15), dpi=100)
gs = GridSpec(3, 4, figure=fig, left=0.02, right=0.99, top=0.93, bottom=0.04, wspace=0.12, hspace=0.18)
fig.suptitle("STARLIGHT KAFESİ — hesap meselesinin bütün unsurlarını kayıpsız taşıyan, birbirine dik bölgelerden kurulu koordinat sistemi", fontsize=17, fontweight="bold")

# A: bagetler
A = fig.add_subplot(gs[0:2, 0:2], projection="3d")
silindir(A, "x", (0, 0, 0), 9, 0.55, "#c9a66b")
silindir(A, "y", (0, 0, 2.4), 9, 0.55, "#b08968")
A.plot([0, 0], [0, 0], [-3.4, 1.8], color=GRI, lw=4, alpha=0.6)
A.text(0, 0, -4.4, "zaman ekseni  t  (adım 0 … 4096)", fontsize=9, ha="center", color=GRI)
Ic = (-3.2, 0, 0); Hc = (3.2, 0, 0); Lc = (0, -3.2, 2.4); Mc = (0, 3.2, 2.4); Tc = (0, 0, -2.6)
for c, r, rn in ((Ic, 0.95, MAVI), (Hc, 1.15, YESIL), (Lc, 1.0, TURUNCU), (Mc, 1.0, MOR), (Tc, 0.8, KIRMIZI)):
    kure(A, c, r, rn)
t4 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
ic_eksenler(A, Ic, 0.95, t4, MAVI, ["+", "−", "×", "÷"])
rng = np.random.default_rng(3)
fan = [(math.cos(a), math.sin(a) * 0.6, math.sin(a * 1.7) * 0.7) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
ic_eksenler(A, Hc, 1.15, fan, YESIL)
ic_eksenler(A, Lc, 1.0, [(1, 0, 0), (0.8, 0, 0.35), (0.6, 0, 0.7), (0.4, 0, 1.0)], TURUNCU)
ic_eksenler(A, Mc, 1.0, [(1, 0, 0), (0, 1, 0), (0, 0, 1)], MOR, ["2", "3", "5"])
ic_eksenler(A, Tc, 0.8, [(1, 0, 0), (0, 1, 0), (0, 0.6, 0.8)], KIRMIZI)
A.text(Ic[0], Ic[1], Ic[2] - 1.9, "İŞLEM", ha="center", fontsize=13, color=MAVI, fontweight="bold")
A.text(Hc[0], Hc[1], Hc[2] - 2.0, "HÜCRE", ha="center", fontsize=13, color=YESIL, fontweight="bold")
A.text(Lc[0], Lc[1], Lc[2] + 1.8, "SAYI · doğrusal", ha="center", fontsize=13, color=TURUNCU, fontweight="bold")
A.text(Mc[0], Mc[1], Mc[2] + 1.8, "SAYI · çarpımsal", ha="center", fontsize=13, color=MOR, fontweight="bold")
A.text(Tc[0], Tc[1], Tc[2] - 1.5, "TARİH", ha="center", fontsize=13, color=KIRMIZI, fontweight="bold")
fig.text(0.03, 0.40, "İŞLEM bölgesi (4 eksen: + − × ÷): bir komutta tek eksen yanar.\nHÜCRE bölgesi (48 eksen, oda 0…47): kaynak1, kaynak2, yazılan birer birim vektör;\n   oda adları değişmez-simetri olduğundan bölüm uzayında tek eksen kalır: doluluk |S| ≤ 48.\nSAYI·doğrusal (x ∈ 1…sinir): + ve − burada ötelemedir.  SAYI·çarpımsal (asal üs eksenleri): × ve ÷ burada ötelemedir.\nTARİH (hedef bayrakları, yalnız 0→1): hedef, tarihte yanınca tamamdır, ezilse de söner.\nZaman ekseni: adım 0…4096.   Baget I (komut tarafı) baget II (sayı tarafı) ile diktir; bölge içi eksenler de birbirine diktir.", fontsize=9.5, va="top", color="black")
A.set_xlim(-4.6, 4.6); A.set_ylim(-4.6, 4.6); A.set_zlim(-4.6, 4.6); A.set_axis_off(); A.view_init(18, -58)
A.set_title("A. Bütün bölgeler: iki dik baget, kürelerin içinde iç eksenler, aşağıda zaman", fontsize=12, loc="left")

# B: 4 eksenli işlem bölgesi
B = fig.add_subplot(gs[0, 2], projection="3d")
for d, ad, rn in zip(t4, ["+ toplama", "− çıkarma", "× çarpma", "÷ bölme"], [MAVI, "#1a365d", MOR, TURUNCU]):
    d = np.array(d, float) / math.sqrt(3)
    B.plot([0, d[0]], [0, d[1]], [0, d[2]], lw=4, color=rn); B.text(*(d * 1.2), ad, color=rn, fontsize=10, ha="center")
B.set_axis_off(); B.set_xlim(-1, 1); B.set_ylim(-1, 1); B.set_zlim(-1, 1); B.view_init(20, 30)
B.set_title("B. İşlem bölgesi I ⊂ ℝ⁴: dört eksen birbirine dik\n(resimde dört dik eksenin gölgesi tetrahedron gibi görünür)", fontsize=11, loc="left")

# C: çarpımsal harita, 2^a 3^b 5^c <= 30
Cc = fig.add_subplot(gs[0, 3], projection="3d")
N = 30; renk = plt.cm.viridis
pts = [(a, b, c) for a in range(6) for b in range(4) for c in range(3) if 2 ** a * 3 ** b * 5 ** c <= N]
v = [2 ** a * 3 ** b * 5 ** c for a, b, c in pts]
Cc.scatter([p[0] for p in pts], [p[1] for p in pts], [p[2] for p in pts], c=v, cmap=renk, s=70)
for (a, b, c), x in zip(pts, v):
    Cc.text(a, b, c + 0.15, str(x), fontsize=7)
aa = np.linspace(0, 5, 6); bb = np.linspace(0, 3, 4)
AA, BB = np.meshgrid(np.linspace(0, math.log(N) / math.log(2), 10), np.linspace(0, math.log(N) / math.log(3), 10))
CC = (math.log(N) - AA * math.log(2) - BB * math.log(3)) / math.log(5)
CC = np.where(CC >= 0, CC, np.nan)
Cc.plot_surface(AA, BB, CC, alpha=0.18, color=MOR)
Cc.set_xlabel("e₂"); Cc.set_ylabel("e₃"); Cc.set_zlabel("e₅"); Cc.view_init(22, 40)
Cc.set_title("C. Çarpımsal harita: sayı = üs vektörü (sinir=30)\n× ve ÷ ötelemedir; geçerli bölge: e≥0 ve Σ eᵢ·ln pᵢ ≤ ln sinir", fontsize=10, loc="left")

# D: doğrusal harita + bağ eğrisi
D = fig.add_subplot(gs[1, 2:4])
xs = np.arange(1, 31)
D.hlines(0, 0.5, 30.5, color=TURUNCU, lw=4)
sc = D.scatter(xs, np.zeros_like(xs), c=xs, cmap=renk, s=60, zorder=3)
for x in xs: D.text(x, -0.12, str(x), ha="center", fontsize=7)
D.set_ylim(-1.2, 2.6); D.set_xlim(0, 31); D.set_yticks([])
D.annotate("", xy=(10, 0), xytext=(3, 0), arrowprops=dict(arrowstyle="->", color=TURUNCU, lw=2, connectionstyle="arc3,rad=-0.5"))
D.text(6.5, 0.9, "+7 : 3→10 (toplama = ötelemedir)", color=TURUNCU, fontsize=9, ha="center")
D.annotate("", xy=(12, 0), xytext=(4, 0), arrowprops=dict(arrowstyle="->", color=MOR, lw=2, connectionstyle="arc3,rad=0.5"))
D.text(8, -0.95, "×3 : 4→12 (çarpım haritasında ötelemedir, bu haritada sıçrama)", color=MOR, fontsize=9, ha="center")
D.set_title("D. Doğrusal harita Vₐ: aynı sayı iki haritada iki yerde durur; BAĞ  x = çarpım(pᵢ üzeri eᵢ)  (renkler aynı sayıyı gösterir). Güçlük bu iki haritanın yapışmasındadır.", fontsize=10, loc="left")
D.spines[["top", "right", "left"]].set_visible(False)

# E: örnek yol
E = fig.add_subplot(gs[2, 0:3])
adim = [("", 3, None), ("3÷3", 3, 1), ("3+1", 3, 4), ("4+3", 4, 7), ("7×4", 7, 28), ("28÷7", 28, 4), ("4+7", 4, 11)]
oda = [(3, None), (3, 1), (3, 4), (7, 4), (7, 28), (7, 4), (11, 4)]
gecen = [None, "÷", "+", "+", "×", "÷", "+"]
tarih = [(0, 0), (0, 0), (0, 0), (0, 0), (0, 1), (0, 1), (1, 1)]
E.set_xlim(-1.3, 7.6); E.set_ylim(-1, 6.6); E.axis("off")
E.text(-1.25, 5.8, "komut", fontsize=10, fontweight="bold"); E.text(-1.25, 4.3, "oda 0", fontsize=10, fontweight="bold"); E.text(-1.25, 3.1, "oda 1", fontsize=10, fontweight="bold")
E.text(-1.25, 1.9, "harita", fontsize=10, fontweight="bold"); E.text(-1.25, 0.7, "tarih\n(11, 28)", fontsize=10, fontweight="bold")
komutlar = ["başlangıç", "÷ 3,3→1", "+ 3,1→4", "+ 4,3→7", "× 7,4→28", "÷ 28,7→4", "+ 7,4→11"]
yazilan = [None, 1, 1, 0, 1, 1, 0]
for i in range(7):
    E.text(i + 0.5, 5.8, komutlar[i], ha="center", fontsize=9)
    for j, (yy, z) in enumerate(((4.3, oda[i][0]), (3.1, oda[i][1]))):
        yaz = (yazilan[i] == j)
        E.add_patch(Rectangle((i + 0.1, yy - 0.4), 0.8, 0.8, fc="#fefcbf" if yaz else "white", ec="black", lw=2 if yaz else 1))
        E.text(i + 0.5, yy, "∅" if z is None else str(z), ha="center", va="center", fontsize=13)
    g = gecen[i]
    if g:
        c = TURUNCU if g in "+−" else MOR
        E.add_patch(Rectangle((i + 0.1, 1.5), 0.8, 0.8, fc=c, alpha=0.8)); E.text(i + 0.5, 1.9, "doğrusal" if g in "+−" else "çarpımsal", ha="center", va="center", color="white", fontsize=9)
    for k in range(2):
        E.add_patch(Rectangle((i + 0.15 + 0.4 * k, 0.3), 0.3, 0.6, fc=KIRMIZI if tarih[i][k] else "white", ec="black"))
E.set_title("E. Bir program bu koordinatlarda bir yol: başlangıç {3}, hedef {11, 28}, sinir 30, 2 oda — 6 komut, ölçülen en az adım (sığmasa 5). Üç defa harita değiştirir.", fontsize=11, loc="left")

# F: geçiş dağılımı
F = fig.add_subplot(gs[2, 3])
dag = {0: 16, 1: 66, 2: 27, 3: 11}
F.bar(list(dag), list(dag.values()), color=[GRI, MOR, TURUNCU, KIRMIZI])
for k, vv in dag.items(): F.text(k, vv + 1, str(vv), ha="center")
F.set_xlabel("en kısa programlarda asgarî harita değişimi"); F.set_ylabel("örnek sayısı (120)"); F.set_xticks(list(dag))
F.set_title("F. Ölçüm: 120 örnekte güçlük en çok\nbir iki haritada geçişte toplanıyor", fontsize=10, loc="left")
yol = [("bol", 0, 0, 1), ("topla", 0, 1, 1), ("topla", 1, 0, 0), ("carp", 0, 1, 1), ("bol", 1, 0, 1), ("topla", 0, 1, 0)]
import sys; sys.path.insert(0, ".")
from dogrula_yol import calistir
assert calistir(30, [3], yol) == ([11, 4], [1, 4, 7, 28, 4, 11]), "yol Lean kuralına uymuyor"
fig.savefig("KOORDINAT_SISTEMI.png")
print("tamam")
