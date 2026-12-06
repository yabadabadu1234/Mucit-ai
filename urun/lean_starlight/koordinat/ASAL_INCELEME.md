# Asal sayıların bu meselede yeri (ölçülmüş)

Suâl: En az adedi asal sayılar belirler mi? Ölçü: başlangıç {1}, sinir 200, dört işlem, oda sınırsız; 1..200'ün her sayısı için gerçek asgarî adet (koordinat/asal_olcu.py; dağılım 0:1, 1:1, 2:2, 3:5, 4:16, 5:50, 6:100, 7:25).

1. Belirlemez. Aynı klasik değişmezli asal çiftleri farklı adet taşır (11:4, 13:5 · 83:5, 89:6 · 71:6, 113:7 · 193:6, 131:7; hepsi doğrulandı). Asal çarpan sayısı Ω ile ortalama adet hemen hiç değişmez (Ω=1: 5,70; Ω=2: 5,63; Ω=3: 5,60; Ω=4: 5,36). Asallık adedi yarım adım kadar oynatır: 51..100 bandında asal ortalaması 5,80, bileşik 5,45; 101..150: 6,50 ve 5,92; 151..200: 6,64 ve 6,21. Adedi esas belirleyen sayının büyüklüğüdür (kuvvet kulesi: 1→2→4→16→256).
2. Asalın yapısal imzası var. Başlangıç {1}'ken çarpma ve bölme tek başına hiçbir yeni sayı üretmez; ilk yeni sayı 2 = 1+1'dir ve asaldır. Asal bir sayının son adımı çarpma olamaz; ya topla, ya çıkar, ya da bir katından bölme olmalıdır.
3. Ölçülen imza: asal p için c(p) − min(c(p−1), c(p+1)) ∈ {0, 1} (45 asalın 39'unda 1, 6'sında 0, hiçbirinde −1). Bileşiklerde aynı fark {−1: 32, 0: 78, +1: 42}. Yani asallar komşularından hiçbir zaman ucuz değildir; bileşikler çarpımsal haritadan indirim alabilir. (Üst sınır c(n) ≤ min(c(n−1), c(n+1)) + 1 herkes için zaten doğrudur çünkü 1 hep canlıdır.)
4. Asallar çarpımsal haritadan da yararlanır: dört işlem maliyeti eksi yalnız toplama-çıkarma maliyeti, asallarda {−4:1, −3:16, −2:16, −1:8, 0:5}. Yani asal, komşu bileşikler (örneğin 83 = 81+2) üzerinden çarpımsal harita kazancı alır.
5. Hüküm: asallık bir alt-üst sınır ve bir imza verir, kesin adedi vermez. Kesin adedin taşıyıcısı sayının kendisi değil, ara sayıların üretim çizgesidir.
