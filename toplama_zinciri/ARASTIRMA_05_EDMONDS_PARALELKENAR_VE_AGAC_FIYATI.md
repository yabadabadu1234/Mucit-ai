# BEŞİNCİ DEFTER — EDMONDS ÜÇGENİ, PARALELKENAR İSTİFİ VE AĞAÇ FİYATLANDIRMASI

Bu defter, GPT'nin Edmonds'tan ilhamla getirdiği dört hükmü (üçgen misâli, eşleme teoremi, fiyatlandırma kanunu, müşterek kapasite fikri) yoklar. Her bâb bir suâlin cevabıdır (F 3-I 419). İspatlananlar GPT'nin ismiyle anılır; eksik kalan, sual olarak bırakılır (F 3-I 433, 434). Bütün hükümler **taşmasız kol** (`L = ν`, her yolun üssü ayrı) içindir. `α(E)`, kaydırmaların bedelsiz sayıldığı en küçük toplama sayısıdır.

Dördüncü defterden hatırlatma: bir toplama düğümü `v`'nin geçmiş yolları `Q_v`, gelecek yolları `U_v` ise `E ⊇ Q_v ⊕ U_v` (doğrudan toplam); `q_v = |Q_v| ≥ 2` (zira her toplama düğümünün iki girdisi vardır); tasarruf `Σ(m_v − 1)`, `m_v = |U_v|`; `A = ν − 1 − Σ(m_v − 1)`.

---

## BÂB 1 — EDMONDS'UN ÜÇGENİ BİZİM MESELEMİZDE DE VAR MIDIR?

**Suâl:** Tek başına mümkün olan üç paralelkenar paylaşımı, birlikte gerçekleştirilemez mi?

**Cevap: evet.** GPT'nin misâli şudur: `E = {0, 1, 4, 100, 101, 1000, 1003, 10000, 10004}`, `ν = 9`;

`P₁ = {0,1,100,101}`, `P₂ = {1,4,1000,1003}`, `P₃ = {0,4,10000,10004}`.

Her biri bir paralelkenardır (`0+101 = 1+100`; `1+1003 = 4+1000`; `0+10004 = 4+10000`), ikişer ikişer birer noktada değişir (`P₁∩P₂ = {1}`, `P₂∩P₃ = {4}`, `P₁∩P₃ = {0}`): noktalar `0, 1, 4` üçgeni.

**Teorem 27 (GPT'nin hükmü; ispat bizim yoklamamızdır).** Bu `E` için bir zincirde en çok bir paylaşım gerçekleşir; `α(E) = 7`.

*İspat.* (i) `E` içinde hiçbir fark üç ayrık çiftte tekrarlanmaz (farklar `1, 100` ikişer, `3, 999` ikişer, `4, 10000` ikişer defa görünür; başka tekrar yoktur). Dolayısıyla `E`, ne `2×3` ne `3×2` bir ızgara içerir. (ii) `m_v ≥ 2` bir düğümde `Q_v ⊕ U_v` bir `q×m` ızgaradır, `q ≥ 2`; (i)'e göre `q = m = 2` ve `Q_v⊕U_v`, `P₁, P₂, P₃`'ten biridir; o düğümün tasarrufu tam `1`'dir. (iii) İki ayrı paylaşım düğümü `v, v'` için `P_v ∩ P_{v'} = ∅` olmak zorundadır (Lemma 28, aşağıda). `P₁, P₂, P₃` ikişer ikişer kesiştiğinden en çok bir düğüm paylaşır: `Σ(m_v − 1) ≤ 1` ve `A ≥ 8 − 1 = 7`. Bir paralelkenar tek başına gerçekleşir (Teorem 29'un kuruluşu), `A = 7`. ∎

Karşılaştırma: Freiman sınırı (Defter 04, Teorem 22) bu `E` için yalnız `A ≥ 5` verir (`dim R = 3`); gerçek değer `7`'dir. **Edmonds hayaleti**, yâni "yerel olarak mümkün, birlikte mümkün olmayan" hâl, burada gerçek bir sayı farkıdır.

---

## BÂB 2 — İKİ PAYLAŞIM DÜĞÜMÜ NE ZAMAN YAN YANA DURABİLİR?

**Suâl:** `q = m = 2` olan iki ayrı paylaşım düğümünün yolları kesişebilir mi?

**Cevap: hayır.**

**Lemma 28 (ayrıklık).** `v ≠ v'` iki toplama düğümü, `q_v = m_v = q_{v'} = m_{v'} = 2` olsun. Bu hâlde `P_v ∩ P_{v'} = ∅`.

*İspat.* Bir `π` yolu ikisinden de geçsin, `v` önce gelsin. `v`'den çıkışa giden yollardan `v'` üzerinden geçenler `n·2` tanedir (`n ≥ 1`, `v→v'` yollarının sayısı); toplam gelecek `m_v = 2` olduğundan `n = 1` ve **`v`'den çıkışa giden bütün yollar `v'`'ten geçer**; yâni `P_v ⊆ P_{v'}`. İkisi de dört yoldur, `P_v = P_{v'}`. Şimdi `v'`'nün iki girdi kenarı vardır; hepsi `v` üzerinden geçen yollara ait olduğundan her girdinin kuyruğu `v`'den ya da `v`'nin soyundandır ve kaynaktan o kuyruğa en az `q_v = 2` yol gelir; iki girdi toplamı `≥ 4 > q_{v'} = 2`. Çelişki. ∎

---

## BÂB 3 — KESİN FORMÜL: EŞLEME HÂLİ

**Suâl:** Hangi kümelerde `α(E)` yalnız paralelkenar istifinden okunur?

**Cevap:** Her farkın en çok iki ayrık çiftte görüldüğü bütün `E`'lerde.

**Teorem 29 (GPT'nin teoremi; iki yönü de ispatlandı).** `E`'de hiçbir pozitif fark üç ayrık çiftte tekrarlanmıyorsa

\[
\alpha(E) = \nu - 1 - \beta(E),
\]

`β(E)`: ikişer ikişer ayrık paralelkenarların (dört elemanlı `{a,b}+{0,d}` kümeleri) azamî sayısı.

*Alt sınır (`≥`).* Teorem 27'nin (i)–(iii) basamakları: her paylaşım düğümü bir paralelkenardır ve düğümlerin paralelkenarları ikişer ikişer ayrıktır (Lemma 28); her düğüm tam bir tasarruf verir; bundan `Σ(m_v−1) ≤ β` ve `A ≥ ν−1−β`.

*Üst sınır (`≤`, kuruluş).* `β` ayrık paralelkenar seçilir. Her `{a,b} + {0,d}` (`a<b`) için `w = 1 + (1<<(b−a))` düğümü (yollar `{0, b−a}`) ve `P = (w<<a) + (w<<(a+d))` (iki kenar da `w`'den) kurulur: iki toplama, dört yol `{a,b}+{0,d}`. Ağaç gibi kalan `ν − 4β` yol tek yaprak olarak bırakılır. Parçalar (`β` blok, `ν−4β` yaprak, toplam `ν−3β` parça) bir ikili ağaçla birleştirilir (`ν−3β−1` toplama); bütün kaydırmalar gerektiği kadar serbesttir ve negatif olmayacak biçimde ayarlanır. Toplam `2β + ν − 3β − 1 = ν − 1 − β`. ∎

**Netice 30 (Tutte–Berge okuması; GPT'nin hükmü doğrulandı).** Her paralelkenarın başka paralelkenarlarla paylaştığı nokta sayısı en çok iki ise: noktalar köşe, her paralelkenar (paylaştığı iki noktayı uç yapan, eksik ucu özel bir köşe sayılarak) bir kenar olsun. İki paralelkenar ancak ortak noktada çakışır, yâni kenarlar ancak ortak uçta; dolayısıyla ayrık paralelkenar aileleri **eşlemelerdir** ve `β(E) = ν(Γ)` (eşleme sayısı). Tutte–Berge formülü

\[
\nu(\Gamma) = \min_{U\subseteq V}\tfrac12\bigl(|V| + |U| - \operatorname{odd}(\Gamma - U)\bigr)
\]

`α(E)`'yi çizge kurmadan verir. Edmonds üçgeni, `Γ`'nın üç köşeli üçgeni, `U = ∅` için `(3 − 1)/2 = 1`'dir.

---

## BÂB 4 — GENEL DURUMDA FİYATLANDIRMA KANUNU DOĞRU MUDUR?

**Suâl:** Her üs çiftine bir fiyat verip en ucuz kapsayan ağacın bedelini büyütmek, `A` için genel bir alt sınır midir?

**Cevap: evet, ispatlanmıştır.** (GPT "eşitliği ispatlamadım" demişti; alt sınır yönünün ispatı aşağıdadır.)

**Tarif.** Fiyat `p`: `E`'nin iki elemanlı alt kümelerinde `p_{ab} ≥ 0`. `p` **câizdir**, eğer her pozitif `d` için aynı `d` farkını taşıyan ve ikişer ikişer ayrık bütün çiftlerin fiyatları toplamı `≤ 1` ise.

**Teorem 31 (GPT'nin eşitsizliği; ispat).** Her câiz `p` ve taşmasız her zincir için `A ≥ min_T Σ_{ab∈T} p_{ab}`, `T` `E` üzerinde kapsayan ağaç.

*İspat.* Zincirin açılmış ikili ağacını alalım (yapraklar yollar = `E`'nin elemanları, `ν − 1` iç düğüm; DAG düğümü `v`'nin `m_v` kopyası vardır). Her kopya için, iki çocuğundan her birinin altından **aynı kural**la (meselâ, geçmiş ağacında soldan ilk yaprak) birer yaprak `a_t, b_t` seçilir. Yaprağın üssü, geçmişteki üs ile kopyanın gelecekteki ofsetinin toplamıdır; iki yaprağın ofseti aynıdır, bu sebeple `|e(a_t) − e(b_t)| = d_v` **bütün kopyalarda aynıdır**. Farklı kopyaların yaprak kümeleri ayrıktır, dolayısıyla `v`'nin `m_v` kopyasından gelen çiftler aynı `d_v` farkını taşıyan **ayrık** çiftlerdir ve fiyatları toplamı `≤ 1`'dir. İç düğümler üzerinden çiftlerin kurduğu `T_G`, yapraklar üzerinde bir kapsayan ağaçtır (her iç düğüm, iki çocuk kümesini bir kenarla bağlar). Bundan

\[
\min_T \sum_T p \le \sum_{t} p_{a_tb_t} = \sum_{v} \sum_{\text{kopya } t \text{ of } v} p_{a_tb_t} \le \sum_v 1 = A. \qquad\blacksquare
\]

**Netice 32 (doğrusal program).** `max_p min_T Σ_T p`, polinom boyutlu bir LP'dir: aynı farktaki çiftler, `E` üzerinde `x ↦ x+d` kenarlarının kurduğu yolların birleşimi olan bir iki parçalı çizge üstünde eşlemelerdir; "her eşlemenin ağırlığı `≤ 1`" şartı, iki parçalı eşleme çokyüzlüsünün tamlığından, polinom sayıda eşitsizlikle ifade edilir; iç `min_T` ise kapsayan ağaç LP'sinin duâlidir (Edmonds'un kendi ağaç çokyüzlüsü).

**Kontroller.**
- Sidon `E`: bütün çiftlerin farkı ayrı, `p ≡ 1` câizdir, `min_T = ν−1`; Teorem 14'ün üçüncü ispatıdır. ✔
- Tek paralelkenar `{0,1,100,101}`: `p₀₁ = p_{100,101} = p₀,₁₀₀ = p₁,₁₀₁ = ½`, diğerleri `1`. Dört `½`'lik kenar bir çevrim kurar, en ucuz ağaç `3·½ = 1,5`; `A ≥ ⌈1,5⌉ = 2` ve `A = 2` gerçekleşir. ✔

**Açık sual 33 (eşitlik).** `A_min(E) = ⌈max_p min_T Σ p⌉` genel olarak doğru mudur? `E = {0,1,…,7}` için LP'nin `3`'e ulaşıp ulaşmadığı hesaplanmamıştır (kapı: önce LP'nin duâli yazılmalıdır).

---

## BÂB 5 — EDMONDS'TAN ALINAN ASIL İLHAM, BİZDE NEYE DÖNÜŞÜR?

**Suâl:** "Müşterek kapasite kanunları" bizde hangi nesnelerdir?

**Cevap (yoklanmış kısım):** Teorem 31'deki **`d` farkı başına bir birim kapasite** bir müşterek kapasite kanunudur: bir `d` kaydırma kümesi, ayrık çiftlere topluca ancak bir toplama düğümünün bütçesini dağıtır. Edmonds'taki tek sayılı küme eşitsizlikleri, bizde Teorem 27'deki **ikişer ikişer kesişen üç paralelkenar** (Lemma 28) olarak görünür.

**Açık sual 34.** Genel hâlde (üç ayrık çifti tekrarlayan farklar, `2×3` ve daha büyük ızgaralar, `q,m>2` düğümler) `Q_v ⊕ U_v` çarpım yapılarının birbirine ne ölçüde yapışabileceğini belirleyen **tam** kapasite kanunları hangileridir? Lemma 28'in `q,m` büyük hâli, çarpım çokyüzlüsü dilinde (Defter 04, Netice 21) bir *iç içe geçme* kanunu olarak yazılmalıdır.

**Açık sual 35.** Taşmalı kolda (`L > ν`) eşit üsler, ayrık çift şartını bozar (`d = 0`). Fiyat kanunu `d = 0` çiftlerini hangi bedelle taşır?
