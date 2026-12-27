# DÖRDÜNCÜ DEFTER — AKIŞ ÇOKGENİ, KUYRUK DEĞİŞTİRME VE FREIMAN MERTEBESİ

Bu defter, arkadaşımız GPT'nin getirdiği üç iddiayı (taşma derinliği ispatı, `rank P = A+1`, kuyruk değiştirmelerinin bütün bağıntıları üretmesi) yoklayıp ispatıyla deftere geçirir, ardından bunlardan doğan yeni bir alt sınırı ve yeni bir bakışı kurar. Her bâb bir suâlin cevabıdır (F 3-I 419). Yoklanmadan hiçbir hüküm "ispatlandı" diye yazılmamıştır (F 3-I 433).

Hatırlatma: `A` toplama düğümü sayısı, `S` kaydırma sayısı, `D` çıkış polinomunun derecesi, `L` çıkış polinomunun katsayı toplamı, `ν` ikilik açılımdaki bir sayısı, `λ = ⌊log₂N⌋`, `m = λ − D` taşma derinliği, `w = S − D` israf, `s = ℓ − λ`.

---

## BÂB 1 — TAŞMA DERİNLİĞİ, SÂBİT `s` ALTINDA SINIRLI MIDIR?

**Suâl:** Artan bir toplama zincirinde, uzunluğu `λ + s` olan bir zincirin kaldırılmış hâlindeki toplama düğümü sayısı `A` ve taşma derinliği `m`, yalnız `s`'ye bağlı bir sayıyla sınırlanabilir mi?

**Cevap: evet.** Bu hüküm arkadaşımız GPT'nindir; ispatı aşağıda yoklanmış hâliyle yazılmıştır.

**Teorem 15 (GPT; yoklandı).** `a₀=1 < a₁ < … < a_ℓ = N` artan bir zincir olsun. Her adım için `dᵢ = 1 − log₂(aᵢ/aᵢ₋₁)` denilsin. Bu hâlde:

1. Her `dᵢ ≥ 0`'dır; zira `aᵢ ≤ 2aᵢ₋₁`.
2. `Σ dᵢ = ℓ − log₂N ≤ ℓ − λ = s`'dir (teleskop toplamı).
3. Kendi kendine toplama (kaydırma) olmayan, yani iki ayrı indisin toplandığı her `i ≥ 2` adımında `aᵢ ≤ aᵢ₋₁ + aᵢ₋₂ ≤ 3aᵢ₋₂` olduğundan `aᵢ/aᵢ₋₂ ≤ 3` ve dolayısıyla `dᵢ₋₁ + dᵢ ≥ 2 − log₂3 = log₂(4/3)`'tür.
4. Her `dⱼ`, en çok iki çift (`(j−1,j)` ve `(j,j+1)`) içinde sayılır. Toplama adımlarının sayısı `A` olduğundan `A·log₂(4/3) ≤ 2Σdᵢ ≤ 2s`.

Netice: **`A ≤ ⌊2s / log₂(4/3)⌋ = ⌊4,8188…·s⌋`**.

Ayrıca `N = P(2) ≤ L·2^D ≤ 2^{A+D}` ve `2^λ ≤ N` olduğundan `λ ≤ A + D`, yâni **`m ≤ A`**. Dolayısıyla taşma derinliği `m ≤ 4,82·s`'dir.

*Dikkat:* Bu hüküm, zincirin uzunluğu `λ+s` olan **her** artan zincir için geçerlidir, yalnız optimum için değil; zira ispatta yalnız `ℓ − λ ≤ s` kullanılmıştır.

**Netice 16 (sonlu iskelet).** Sâbit `s` için, uzunluğu en çok `λ(N)+s` olan zincirlerin kaldırılmış iskeletleri **sonlu sayıdadır** (her toplamanın iki girdisi, en çok `A` düğüm arasından seçilir). Her iskelet için `N = Σ_p 2^{e_p}`, `e_p = Σ_{ε∈p} x_ε`, `x ∈ ℕ^{kenar}`'dir. Bundan `{N : ℓ(N) ≤ λ(N)+s}` kümesi, `⟨ℕ, +, 2^x⟩` yapısında (Semenov) formülle tanımlanır; bu yapının teorisi karar verilebilirdir.

**Sâkıncalı bir sonuç, açıkça yazılır:** Bu küme `2`-otomatik (düzenli dil) **değildir**. Meselâ üç pozisyonu `a, b, a+b` olan bir ikilik dize ailesi, pompalama lemmasıyla düzenli olamaz: `a+b` pozisyonunun, diğer ikisinin pozisyonlarının toplamı olduğunu bir sonlu otomat doğrulayamaz. Bundan dolayı Büchi aritmetiği değil, üs değişkenli Semenov aritmetiği lâzımdır. Defter 01'de yazılan "`s` sâbitken taşmasız kol Presburger'dir" hükmü üs koordinatlarına aittir ve bâkîdir; N koordinatında düzenlilik hükmü **yoktur**.

---

## BÂB 2 — `rank P = A+1` DOĞRU MUDUR?

**Suâl:** Kaynaktan çıkışa giden bütün yolların kenar-kullanım vektörlerinin gerdiği uzayın boyutu nedir?

**Cevap:** `A+1`'dir.

**Teorem 17 (GPT; ispat yoklandı).** `G`, kaldırılmış iskeletin çizgesi olsun: tek kaynak (sayı `1`), `A` toplama düğümü, her toplama düğümünün **iki** gelen kenarı (aynı düğümden iki ayrı kaydırma kolu gelirse bunlar iki ayrı kenardır), çıkış polinomu bir son kaydırmaya sahipse bir de son kenar. Her düğüm kaynaktan çıkışa giden bir yol üzerindedir. Bu hâlde `ν`-yol-matrisi `P` (satırlar yollar, sütunlar kenarlar) için `rank P = A + 1`'dir.

*İspat.* Yolların vektörleri `{y ∈ ℝ^E : her iç düğümde akış korunur}` uzayında yatar; bu uzayın boyutu `E − (V − 2)`'dir (korunum şartları bağımsızdır, çizge bağlantılıdır). Her kenar bir yol üzerinde olduğundan her kenarı içeren pozitif bir akış (her kenar için bir yolun toplamı) vardır; pozitif akış, akış uzayının iç noktasıdır; dolayısıyla yollar bütün akış uzayını gerer. Toplama düğümlerinin iki gelen kenarı vardır: `E = 2A`, `V = A+1` (son kaydırma varsa `E = 2A+1`, `V = A+2`); her iki hâlde `E − V + 2 = A + 1`. ∎

---

## BÂB 3 — BÜTÜN YOL BAĞINTILARINI KUYRUK DEĞİŞTİRMELERİ MI ÜRETİR?

**Suâl:** Yolların kenar-vektörleri arasındaki bütün doğrusal bağıntıları, bir ortak düğümde iki yolun kuyruklarını değiştirmekten doğan dörtlü bağıntılar mı üretir?

**Cevap: evet (ℚ üzerinde).**

**Tarif.** `p₁ = αβ`, `p₂ = α'β'` iki yol olsun ve ikisi de `w` düğümünden geçsin (`α, α'`: kaynaktan `w`'ye, `β, β'`: `w`'den çıkışa). `p₃ = αβ'` ve `p₄ = α'β` olsun. Aralarındaki bağıntı `p₁ + p₂ − p₃ − p₄ = 0`'dır (kenar vektörlerinde). Buna **dikdörtgen bağıntısı** diyelim.

**Teorem 18 (kuyruk değiştirme üretimi).** Yol vektörleri arasındaki bütün ℚ-doğrusal bağıntıların uzayı `K`, dikdörtgen bağıntılarının uzayı `S`'ye eşittir.

*İspat.* `S ⊆ K` aşikârdır. Kaynaktan her `v` düğümüne bir kanonik yol `α_v` ve `v`'den çıkışa bir kanonik yol `β_v` seçilir; `α_v = α_u·ι_v` (`ι_v`: kanonik giren kenar) ve `β_v = ε_v·β_h` (`ε_v`: kanonik çıkan kenar) olsun. Her `ε` kenarı için `c(ε) = α_{tail(ε)}·ε·β_{head(ε)}` denilsin.

(i) Her yol `p = ε₁…ε_k` için `S` modülünde `p ≡ Σᵢ c(εᵢ) − Σᵢ₌₁^{k−1} c(uᵢ)` (`c(u) = α_u β_u`). *Kanıt, tümevarım:* `u₁`'de `p` ile `q = α_{u₁}β_{u₁}` arasında kuyruk değişimi yapılır: `p + q ≡ c(ε₁) + α_{u₁}·ε₂…ε_k`; kalan yol daha kısa bir kuyruğa sahiptir; aynı işlem `u₂, u₃, …`'de tekrarlanır.

(ii) Her iç `v` için `c(v) = c(ι_v) = c(ε_v)` (aynı yol). Bu özdeşleştirmeler çizgesi, kenarlar üzerinde bir ormandır (bir bağ, `v`'ye giren ve `v`'den çıkan iki kenarı birleştirir; her bağ topolojik sırada ileri gider, dolayısıyla çevrim yoktur). Bu sebeple `Π/S`, en çok `E − (V−2)` elemanla gerilir.

(iii) `dim Π/K = rank P = E − V + 2` (Teorem 17). `Π/S → Π/K` örten olduğundan `dim Π/S ≥ E−V+2`; (ii)'den `≤`. Dolayısıyla eşitlik, ve `S = K`. ∎

**Netice 19 (bağıntı sayısı).** Taşmasız kolda (`L = ν`) bağımsız yapısal bağıntıların sayısı `r = dim K = ν − A − 1`'dir ve `r = Σ_v (m_v − 1)` (Defter 03, Teorem 12) ile uyuşur.

**Kontrol (iki yoldan).** Defter 01'deki `23 = 10111₂` misâli: `L = 5`, `ν = 4`, `A = 3`, `S = 3`, `D = 3`, `λ = 4`, `m = 1`, `c = L − ν = 1`, `r = L − 1 − A = 1`. GPT'nin muhasebesi `λ + ν − 1 − ℓ = r − w − (c − m)`: sol `4+4−1−6 = 1`, sağ `1 − 0 − (1−1) = 1`. ✔

---

## BÂB 4 — AKIŞ ÇOKGENİ: NE ÇIKAR?

**Suâl:** Bütün bu yapı, bilinen bir geometrik nesne olarak tarif edilebilir mi?

**Cevap: evet; zincir, bir akış çokgeninin tepelerinin üs-değerleri toplamıdır.**

**Teorem 20 (akış çokgeni gösterimi).** `G` kaldırılmış iskelet olsun. Kaynaktan çıkışa birim akışların çokgeni `𝒫(G) ⊂ ℝ^E` (DAG'larda tepeleri tam olarak kaynak-çıkış yollarıdır) `A` boyutludur ve `L` tepesi vardır. Kenar ağırlıkları `x ∈ ℕ^E` (kaydırma sayıları) için:

\[
N = \sum_{v \in \operatorname{vert}\,\mathcal P(G)} 2^{\langle x, v\rangle}, \qquad \ell = A + \sum_\varepsilon x_\varepsilon .
\]

Yâni **`ℓ(N)`, `N`'i böyle bir çokgenin tepelerinde bir doğrusal fonksiyonelin üslü toplamı olarak yazan en küçük (boyut + toplam ağırlık) bedelidir.**

**Netice 21.** Çokgenin bağımsız afin bağımlılıklarının sayısı (tepe sayısı eksi `A` eksi `1`) olup bunlar Teorem 18'e göre dikdörtgen bağıntılarıyla üretilir. Seri birleşim (bir kesme düğümünde yapışma), çokgenlerin **çarpımıdır**: `𝒫(G₁·G₂) = 𝒫(G₁) × 𝒫(G₂)`; bu sebeple `Δ_a × Δ_b` çarpım simpleksi, `(a+1)(b+1)` tepeli, `a+b` boyutlu çokgendir (Defter 02'deki ızgara ve küp hâlleri bunun özel hâlleridir). Ağaç gibi paylaşımsız iskelet, simpleks verir (`L = A+1`).

*Yön.* Böylece **en kısa zincir** aranışı şu sorunun bir hâli olur: "Tek boyutlu `E` nokta kümesini, en küçük boyutlu bir **akış çokgeninin** tepe kümesinin doğrusal izdüşümü olarak yaz." Bu, çıkıntılı (extended) formülasyon ve kaldırma boyutu dilinin doğrudan karşılığıdır.

---

## BÂB 5 — YENİ BİR ALT SINIR VAR MIDIR?

**Suâl:** Üs kümesinin kendi toplamsal yapısı, `A` için, hesap çizgesine bakılmadan bir alt sınır verir mi?

**Cevap: evet; Freiman mertebesi.**

**Tarif.** `E ⊂ ℤ`, `|E| = ν` olsun. `R(E) ⊆ ℚ^E`, `x + y = z + w` (`x,y,z,w ∈ E`) olan bütün dörtlüler için `e_x + e_y − e_z − e_w` vektörlerinin gerdiği uzay olsun. `𝒜(E) = R(E)^⊥`, yâni toplamsal dörtlüleri koruyan `f : E → ℚ` fonksiyonları uzayı olsun (afin fonksiyonlar `𝒜`'dadır; `dim 𝒜 ≥ 2`; `dim 𝒜 = ν − dim R`). `dim 𝒜(E)`, `E`'nin Freiman evrensel ortam grubunun mertebesine eşittir.

**Teorem 22 (Freiman alt sınırı; ispat yoklandı).** Taşmasız kolda (`L = ν`) bir zincirin kaldırılmış iskeletinde

\[
A \;\ge\; \nu - 1 - \dim R(E) \;=\; \dim\mathcal A(E) - 1,
\]

bu sebeple `s ≥ A ≥ max(⌈log₂ν⌉, dim 𝒜(E) − 1)`.

*İspat.* Yollar ile `E`'nin elemanları arasında (`L = ν`) bir eşleme vardır: `p ↦ e(p)`. Teorem 18'e göre `K` dikdörtgen bağıntılarıyla gerilir. Her dikdörtgen bağıntısı `e(p₁)+e(p₂) = e(p₃)+e(p₄)` eşitliğini verir (aynı kenar çokkümesi, aynı toplam), yâni `E`'nin bir toplamsal dörtlüsüdür. Dolayısıyla `K ⊆ R(E)` ve `r = dim K ≤ dim R(E)`. `A = ν − 1 − r` olduğundan hüküm çıkar. ∎

**Kontroller.**
- Sidon kümesi: `R = 0`, `A ≥ ν − 1`; Defter 03 Teorem 14'ün yeni ve kısa ispatı. ✔
- `E = {0,1,2,3}`: bir dörtlü (`0+3 = 1+2`), `dim R = 1`, `A ≥ 2`; `N = 15`'te `s = 2`. ✔
- Izgara `{0,a}+{0,b,c}` (ν=6): `dim R = 2` (`v₃ = v₂ − v₁`), `A ≥ 3`; Defter 02 Teorem 11 ile uyuşur. ✔
- Küp `{0,1}³` (genel gömme, ν=8): `𝒜` yalnız afin fonksiyonlar, `dim 𝒜 = 4`, `A ≥ 3`. ✔

**Sınır, açıkça yazılır.** `E = {0,1,…,7}` için `dim R = 6`, yâni Teorem 22 yalnız `A ≥ 1` verir; hakikî `A = 3`'tür (`ℓ(255) = 10`, `s = 3`). Fark sebebi şudur: `K ⊆ R(E)` eşitliği ima etmez. Altı bağımsız dörtlü bağıntıdan yalnız `ν − A − 1 = 4` tanesi aynı çizgede birlikte gerçekleşir; `A ≥ ⌈log₂ν⌉` sınırı bu hâlde dörtlü sayısını daraltır. GPT'nin gözlemi (altı münasebetin tamamı tasarrufa çevrilemez) bu sebepten doğrudur ve Teorem 22 ile **birlikte** okunmalıdır.

---

## BÂB 6 — DİFERANSİYEL VE HAAR BAKIŞI NE EKLER?

**Suâl:** Her toplamaya `e^{θ_j}` çarpanı koyunca ve ağaç üzerinde Haar vektörlerine bakınca hangi yeni hüküm çıkar?

**Cevap:** İki hüküm; ikisi de ispatlanabilir fakat yeni **sayı** vermez, yeni **dil** verir.

**Teorem 23 (GPT; yoklandı, diferansiyel okuma).** `v` bir toplama düğümü, `U_v(t)` ona ulaşan yolların, `V_v(t)` ondan çıkışa giden yolların polinomu olsun (`F = Σ …`). Zincir kuralından `∂F/∂θ_v (t,0) = U_v(t)V_v(t)`. `t = 1`'de `V_v(1) = m_v` (yol sayısı), yâni `d_j = ∂_{θ_j}F(1,0)/U_j(1) = m_v` ve tasarruf `Σ(m_v − 1)`'dir. `t = 2`'de ise `∂N/∂θ_v = a_v · V_v(2)`: **bir ara sayının `N`'e katkısı, kendi değeri ile onun "geleceğinin" tam sayısının çarpımıdır.** Bu eşitlik yeni bir kısıt vermez; Teorem 12'nin diferansiyel yazılışıdır.

**Teorem 24 (GPT; ispat çıkarıldı, Haar sâbitliği).** Çizgenin açılmış ikili ağacında (yapraklar yollar, `L` yaprak) her iç düğümün `H = 1_B/|B| − 1_C/|C|` Haar vektörü, farklı düğümler için birbirine diktir (ağaç Haar tabanı). `e : yapraklar → ℕ` fonksiyonunun, `v` düğümünün **her kopyasındaki** Haar katsayısı `⟨H_v, e⟩ = ort(U_B) − ort(U_C)` değerine eşittir (kopyalarda yalnız ortak geleceğin kaymaları vardır ve farkta birbirini götürür). Dolayısıyla `L−1` Haar katsayısından yalnız `A` tanesi **farklı sınıftadır**.

*Bundan çıkan yeni dil:* Bir çizge, hedef fonksiyonun (üs fonksiyonunun) Haar tayfının sâbit-kopya yapısıdır; **paylaşım, tayfta tekrardır.** Hangi tekrarların bir çizgeyle birlikte gerçekleşebileceği, Bâb 5'teki "altı bağıntıdan dördü" sorusunun özüdür.

---

## BÂB 7 — AÇIK SUÂLLER

1. **Birlikte gerçeklenebilirlik cebiri.** `K ⊆ R(E)` olan hangi altuzaylar bir akış çokgeninin bağımlılık uzayıdır? (GPT'nin aradığı "tek hesapta gerçekleşen bağıntıların azamî bağımsız sayısı".) Teorem 20 sayesinde bu sorunun cevabı, "iki-gelen-kenarlı DAG çokgenlerinin afin bağımlılık matroidleri"nin sınıflandırılmasıdır.
2. **Çarpım/seri yapısı.** `𝒫(G₁·G₂) = 𝒫(G₁)×𝒫(G₂)` olduğuna göre, paralel birleşim (toplama düğümü) için çokgen ne olur? (Tahmin değil, sorudur.)
3. **Taşma kolu.** Teorem 22'nin çok-kümeli (`L > ν`, tekrarlı üslü) hâli: eşit üslerin getirdiği bağıntılar dörtlüye girer (`x + y = x' + y`, `x = x'`). `m ≤ log₂L` ile birleşince `s ≥ L − 1 − dim R(E') − log₂L` çıkar; `L` büyüdükçe bu sınırın ne zaman anlamlı olduğu açıktır.
4. **`E = {0..2^k−1}` benzeri yapılı kümeler.** Dörtlü sayısı yetmez; "yapılı" kümeler için hangi ikinci kısıt `A ≥ ν − 1 − r` sınırındaki `r`'yi `ν − 1 − ⌈log₂ν⌉`'ya indirir? (Çarpım çokgeninin tepe sayısı sınırından geldiği sezilir.)
5. **Sayı uzayı.** Semenov aritmetiğinde tanımlanan `{N : s(N) ≤ s}` kümelerinin ikilik açılım dili için hangi (düzenli olmayan) sınıf doğrudur?
