# TOPLAMA ZİNCİRİ ARAŞTIRMASI -- ÜÇÜNCÜ DEFTER

Her bâb bir suâlin cevabıdır (F 3-I 419). Tarifler birinci defterdendir; m_v, bir toplama düğümü v'den çıkışa giden yolların sayısıdır (kaydırmalar sayılmaz).

## Bâb 1. Bir t-zincirinin boyu, çıkışın yapısından tam olarak nasıl yazılır?

Teorem 12 (tasarruf kimliği). Her t-zincirinde, çıkışın katsayı toplamı L = ℓ¹(P) için

  A = L − 1 − Σ_v (m_v − 1)

ve boy r = S + A'dır; toplam, bütün toplama düğümleri v üzerindendir (çıkış için m = 1).

İspat. Çizgeyi çıkıştan geriye doğru açalım: her toplama düğümü, kendisine giden yolların sayısı kadar kopya olur ve açılmış ağaç, yaprakları kaynaktan çıkışa giden yollar olan bir ikili ağaçtır. Yaprak sayısı yol sayısıdır, yani L; ikili ağaçta iç düğüm sayısı L − 1'dir. Her v toplaması açılmış ağaçta m_v defa görünür; öyleyse L − 1 = Σ m_v ve A = Σ 1 olduğundan eşitlik çıkar. ∎

Bu kimliğin mânâsı: **tasarruf, paylaşılan alt toplamların (m_v ≥ 2) fazlalığıdır**. Taşmasız kolda L = ν olduğundan, ℓ = λ + w + (ν − 1) − Σ(m_v − 1).

## Bâb 2. Paylaşılan alt toplam, üs kümesine ne şart koyar?

Lemma 13. Taşmasız kolda v paylaşılıyorsa (m_v ≥ 2), v'nin terimleri Q_v (n_v = |Q_v| terim) çıkışta m_v farklı ötelemede bulunur: E ⊇ Q_v + U_v, U_v = {u₁, …, u_{m_v}} ve |Q_v + U_v| = n_v·m_v.

İspat. v'den çıkışa giden iki ayrı yolun kaydırma sayıları aynı olsaydı çıkışta Q_v'nin her teriminin katsayısı en az iki olurdu; taşmasızlık buna mâni'dir. Öyleyse kaydırma sayıları ikişer ikişer farklıdır. Katsayılar negatif olmadığından terimler birbirini sönümlemez; ve u_i + q = u_j + q' olsaydı katsayı yine ikiye çıkardı. Bu yüzden n_v·m_v terim çift çift farklıdır. ∎

Teorem 14 (Sidon). Taşmasız kolda E bir Sidon kümesi ise s(E) = ν − 1'dir; bütün ν için.

İspat. Tasarruf Σ(m_v − 1) > 0 ise bir v paylaşılır. v bir toplama olduğundan n_v ≥ 2'dir (bir terimli düğüm bir kuvvettir ve omurgada serbesttir). Lemma 13'ten q ≠ q' ∈ Q_v ve u ≠ u' ∈ U_v alınınca u + q, u' + q', u + q', u' + q dört farklı elemandır ve (u + q) + (u' + q') = (u + q') + (u' + q): E Sidon olamaz. Öyleyse Sidon E'de tasarruf sıfır, A = ν − 1 ve s = A + w ≥ ν − 1; üst hudut s ≤ ν − 1 Horner ile bilinir. ∎

Birinci ve ikinci defterdeki ν = 4, 5 neticeleri (Teorem 8, 9, Netice 10) bunun özel hâlleridir.

## Bâb 3. ν = 6, A = 3 ve ν = 8, A = 3 kimlikten nasıl çıkar?

ν = 6, A = 3 ise Σ m_v = 5 ve çıkış için m = 1; kalan iki düğüm için (m_{v₁}, m_{v₂}) ∈ {(1,3), (2,2), (3,1)}. Paylaşılan düğümlerin kaydırma ve girdi sayısı sınırlı olduğundan, bu üç durumun hepsi Teorem 11'in ızgara çarpımına (E = {2 terim} + {3 terim}) varır; ν = 8, A = 3'te Σ m_v = 7, (m) = (3, 2, 1)'e eşdeğer yapı küp çarpımıdır. Bu hesap, Teorem 11'in iskelet taramasını kimlikle yeniden verir ve ν = 7'nin (Σ m_v = 6 ile üç düğüm: (m) toplamı 5) neden taşmasız kolda s = 3 vermediğini gösterir: m = (…) dağılımları, n_v·m_v ≤ ν ve çıkış terim sayısı 7 şartlarıyla birbirini tutmaz.

## Bâb 4. Kimlik taşmalı kola ne söyler?

Taşmalı çıkışta L > ν'dür ve P'nin üs çoklu kümesi E' (katsayılı) 2^e toplamı N'dir. Kimlikten:

  r = S + L − 1 − Σ(m_v − 1), S ≥ D, D = λ − m (taşma derinliği).

23'ün zinciri (1, 2, 3, 5, 10, 20, 23): E' = {3, 3, 2, 1, 0}, L = 5, D = 3, S = 3, tasarruf 1: r = 3 + 4 − 1 = 6 ✓. Kimlik tutarlıdır.

Sıradaki sual: taşma, L − ν kadar "fazla yaprak" ve D'de m kadar kısalma verir; net, D + L − 1 = (λ − m) + L − 1 olduğundan, taşmanın faydası **m − (L − ν)**'dır. Taşma derinliği lemması, bu farkın optimal zincirde sınırlı olduğunu söyler: m − (L − ν) ≤ g(s). Bu, yaprak sayısı ile derinlik arasında bir ölçü eşitsizliğidir ve ispatı tasarruf kimliğinin inceltilmesinden beklenir.

## Bâb 5. Bu kimlik, hangi bilinen alana bağlanır?

Tasarruf kimliği, **en küçük gramer problemi** ile (Kieffer-Yang, Charikar ve ark.) aynı yapıdadır: Çıkış P bir "dizidir", paylaşılan alt toplam bir "kuraldır", tasarruf kuralın kullanım sayısı eksi birdir. Bilinen alt hudutlar (kural sayısı için) ve NP-zorluk neticeleri, ℓ(N) için doğrudan taşınmaz, çünkü burada kurallar öteleme ile kullanılır ve katsayı bir sayıdır; fakat dilbilgisi sıkıştırmanın **"yeniden kullanım = tasarruf"** ilkesi ve onun ispat vasıtaları (kural sayısını sayma, tekrar bağlantı grafı) buraya taşınabilir.

## Bâb 6. Sıradaki sualler

1. Taşma derinliği lemması: m − (L − ν) ≤ g(s).
2. Σ(m_v − 1)'in üst hududu: üs kümesinin dikdörtgen sayısı (toplamsal enerji) ile tasarrufu bağlayan bir eşitsizlik. Böyle bir eşitsizlik ℓ(N) için yeni alt hudut üretir; ilk hedef, Sidon-yakın kümeler.
3. ν = 6, 7, 8, 9 için s = 4 sınıflandırması, kimlikle: Σ(m_v − 1) = ν − 5.
