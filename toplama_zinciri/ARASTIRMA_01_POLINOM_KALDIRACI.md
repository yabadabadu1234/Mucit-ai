# TOPLAMA ZİNCİRİ ARAŞTIRMASI -- BİRİNCİ DEFTER

Her bâb bir suâlin cevabıdır (F 3-I 419). Arama, tarama, deneme ve elle şart yoktur (F 3-I 432); her hüküm ispatla veya sınıflandırma ile yazılmıştır.

## Bâb 1. Tam sayı zinciri, kuvvet serisi zincirine nasıl çıkarılır?

Tarif. Bir **t-zinciri**, 1'den başlayıp iki işlemle büyüyen bir dizidir: **kaydırma** (elde bulunan bir p'den t·p) ve **toplama** (elde bulunan iki p ve q'dan p+q). Her işlem bir adımdır. Unsurlar, negatif olmayan tam katsayılı t-polinomlarıdır.

Teorem 1. ℓ(N) = min C(P), P(2) = N olan her P ∈ ℕ[t] üzerinden; C(P), P'yi veren en kısa t-zincirinin boyudur.

İspat. Tam sayı zincirinde a_i = a_j + a_k adımı j = k ise kaydırmaya, değilse toplamaya çevrilir; p_i(2) = a_i tümevarımla çıkar. Tersine, t-zinciri t = 2 ile değerlendirilince bir toplama dizisi verir; her kaydırma bir a+a adımıdır. Toplama dizisi değere göre dizilince ve tekrarlar atılınca boyu artmaz. ∎

Okuma. Bir t-zincirinin kaydırma ve toplama düğümlerinden müteşekkil çizgesinde, çıkış polinomunun c_k katsayısı, kaynaktan çıkışa giden ve tam k kaydırma geçen yolların sayısıdır. N'in ikili yazılışındaki **taşma** (2·t^k yerine t^(k+1)), bütünüyle (t−2) idealinde yaşar.

## Bâb 2. Zincirin boyu neye ayrışır ve hangi hududlar doğrudan çıkar?

Gösterim: S kaydırma adedi, A toplama adedi, D çıkışın derecesi, L = çıkışın katsayı toplamı (ℓ¹ normu), ν = N'in ikili yazılışındaki bir sayısı, λ = ⌊log₂N⌋.

Lemma 2. S ≥ D. (Çıkışa giden en uzun yoldaki her kaydırma ayrı bir düğümdür.)

Lemma 3. L ≤ 2^A. (Toplama düğümü normu en çok ikiye katlar; kaydırma değiştirmez.)

Lemma 4. ν ≤ L. (Σ c_k 2^k'nın bir sayısı, c_k'ların toplamını aşamaz.) Eşitlik, ancak ve ancak çıkışta taşma yoksa: P, N'in ikili yazılışının kendisidir.

Netice. A ≥ ⌈log₂ν⌉. Taşmasız hâlde D = λ'dır ve ℓ = λ + w + A olur; w = S − D israf kaydırmalarıdır. Böylece **s(N) = w + A**, taşmasız kolda.

## Bâb 3. Taşmasız kolda s(N) hangi kümelerde yaşar?

Tarif. **İskelet**, A toplama düğümü ve sınırlı sayıda kaydırma sürüsünden (koşusundan) müteşekkil bir çizgedir; her toplamanın iki girdisi bir koşunun (koşu, ofset) noktasıdır. Koşu uzunlukları ve ofsetler tam sayı değişkenlerdir.

Teorem 5 (yarı doğrusallık). Her s₀ için, taşmasız kolda s ≤ s₀ olan üs vektörlerinin kümesi, tam sayı noktaları üzerinde sonlu sayıda doğrusal parametreli koninin birleşimidir. Yani Presburger-tanımlanabilirdir.

İspat. s₀ sabitken A ≤ s₀ ve w ≤ s₀; israf koşularının toplam uzunluğu en çok s₀ olduğundan, sürü ve ofset düzeni sonlu sayıda tipten ibarettir, ve bu bir N'e bakarak seçilmez, s₀'ın fonksiyonudur. Her tipte çıkışın üsleri, koşu uzunluklarının 0-1 katsayılı doğrusal birleşimleridir; taşmasızlık, bu doğrusal birleşimlerin ikişer ikişer farklı olmasıdır (sonlu sayıda ≠ şartı). Yarı doğrusal kümelerin sonlu birleşimi ile görüntüsü yarı doğrusaldır. ∎

Teorem 6 (çarpım). E₁ + E₂ doğrudan toplam ise (|E₁ + E₂| = |E₁||E₂|), s(E₁ + E₂) ≤ s(E₁) + s(E₂).

İspat. E₂ iskeletinde "1" düğümünün yerine E₁'in çıkış düğümü konur. Koşular art arda dizilir; kaydırma toplamı D₁ + D₂ = derece olduğundan israf doğmaz. ∎

Netice 7 (küp). E = {0,g₁} + … + {0,g_d} (g'ler çift çift farklı toplam veriyorsa) için s = d = log₂ν; Lemma 3 ile alt hudut aynıdır. Yani N = Π(2^{g_j} + 1) çarpımları, ν bir sayısı verilmişken **azamî tasarruflu** sayılardır. Bu hududu ispatlayan tek şey Lemma 3'tür, arama yoktur.

Teorem 8 (ν = 4, taşmasız kol). ν(N) = 4 ve çıkış taşmasız ise s = 2 ⇔ e₁ + e₄ = e₂ + e₃ (üsler büyükten küçüğe e₁ > e₂ > e₃ > e₄); aksi hâlde taşmasız kolda s = 3'tür.

İspat. A ≥ 2 olduğundan s = 2 yalnız w = 0 ve A = 2 ile olur. Bu hâlde her derece seviyesinde tek kaydırma düğümü vardır (S = D). İlk toplama X = t^a + t^b'dir. Ya X hiç kaydırılmaz, o hâlde ikinci toplama en çok üç terim verir; ya X kaydırılır, o hâlde koşu t^kX'ten ibarettir ve ikinci toplama ya bir t^δ ile üç terim, ya t^mX + t^kX ile (t^m + t^k)(t^a + t^b) verir. Bu, e₁ + e₄ = e₂ + e₃ bağıntısını sağlar. Tersine, bu bağıntıyı sağlayan her dörtlü, m = e₃, k = e₄, a = e₂ − e₄, b = 0 ile bu biçime konur. ∎

Sıkı netice: ν = 4 için ℓ = λ + 2 iken taşmasız kolda **tam olarak bir hiper düzlem** (e₁ + e₄ = e₂ + e₃) vardır. Üs uzayında kod-boyutu birdir. Genel (hiçbir bağıntısı olmayan) dörtlü taşmasız kolda s = 3'tür.

## Bâb 4. "Yalnız sıralama tipi" teklifim neden yanlıştı?

Evvelki cevabımda s(N)'in yalnız aralıkların birbirine göre sıralanışına bağlı olacağını söylemiştim. Bu tashih edilir. Aralığı tekrarlı (1,1,…,1) olan N = 2^k − 1 ve aralığı g'lik tekrarlı (1,2^g,…) sayılar, sıralama bakımından aynı cinstendir; fakat Scholz-Brauer tipi tasarruf yalnız **bağıntılara** bağlıdır. Doğru nesne: üs vektörü e üzerindeki, küçük tam katsayılı **doğrusal bağıntılar kümesidir**, yani bir **hiper düzlem düzeni** (Teorem 8'deki e₁ + e₄ = e₂ + e₃ gibi). Sıralama, bağıntı olmayan hâlin (en genel hücrenin) bilgisidir; tasarruf bağıntı demektir.

Çarpım ailesi için sayısal tutanak: ν = ν₁ν₂ iken s ≤ (ν₁ − 1) + (ν₂ − 1); ν − 1 − s ≥ (ν₁ − 1)(ν₂ − 1). Üs vektörü ν₁ν₂ boyutlu uzayda yalnız ν₁ + ν₂ − 1 serbest parametreli bir alt uzayda yaşar; kod-boyutu (ν₁ − 1)(ν₂ − 1), **tam olarak kazanılan tasarrufa eşittir**. Bu, tasarruf = kod-boyutu kanunu için ilk veridir (Bâb 6'daki açık sual).

## Bâb 5. Taşmalı kolda ne vardır?

Misal: 23 = 2t³ + t² + t + 1 (ℓ(23) = 6, λ = 4, s = 2, ν = 4); zincir 1, 2, 3, 5, 10, 20, 23. Çıkış taşmalıdır (2t³ = t⁴), D = 3 = λ − 1, A = 3. Teorem 8'in çıkışında bulunmaz; yani ν = 4 ve s = 2 olan sayılar iki cinstendir: bağıntılı (taşmasız) ve **taşmalı**.

Taşma hesabı. m = λ − D taşma derinliği olsun. Bu kolda L ≥ N/2^D ≥ 2^m, o hâlde A ≥ m; ve w = S − D için A + w = s + m. Bu hesaptan m'in s ile sınırlı olduğu **çıkmaz**; çıkarmak için bir lemma gerekir.

Açık lemma (taşma derinliği). s(N) ≤ s₀ iken optimal bir zincirde m ≤ g(s₀) olan bir g vardır.

Bu lemma ispatlanırsa, taşmalı kol da sonlu tipli kümelenme yapısına girer (her bir bit kümesi, genişliği s₀ ile sınırlı bir bölgede taşma yapar; kümeler birbirinden uzaktır) ve Teorem 5'in Semenov aritmetiği ⟨ℕ, +, 2^x⟩ içindeki karşılığı çıkar; bu aritmetik karar verilebilirdir. Bu durumda s(N), N'in (küme türleri, kümeler arası bağıntı) verisinin bir fonksiyonu olur.

Dikkat: ℓ(2n) = ℓ(n) + 1 umumî değildir (tek örnek: n = 375494528127'de ℓ(2n) < ℓ(n) + 1 bilinir). Bu, taşmanın alçak üslerle de (art arda sıfırlarla) etkileşebildiğini gösterir; kümelenme yapısında en düşük kümenin konumu ayrı tutulur.

## Bâb 6. Beş ufkun hâli

1. **Mantık.** Teorem 5 (taşmasız kol için Presburger), taşmalı kol için hedef: Semenov aritmetiği; bunun için gereken tek lemma "taşma derinliği"dir.
2. **Tropikal.** Taşmasız kolda s = A + w, her tipte üslerin doğrusal birleşimine bağlı olduğundan, parçalı doğrusal bir fonksiyondur. İkili şahit kurulacak yer: Lemma 3 (norm), ve onun inceltmesi olarak "küp-rütbesi": E, ancak ≤ R koşudan süzülen bir küpün (Σ ε_j g_j) içindeyse A ≥ ... şeklinde bir alt hudut.
3. **Dinamik.** t-zincirinin hâli, eldeki bütün düğümlerin kümesidir (Markov değil); geçiş yapısı çizge yollarıyla sayılır (Bâb 1 okuması). Kitaptaki Ruelle operatörü, taşmasız ve aralıkları büyük kolun yoğunluk operatörü olarak kalır; kesin vuruş zamanı yerine yoğunluk verir.
4. **Topoloji.** Üs uzayında {s ≤ s₀} yarı doğrusal kümelerin tamlayıcısının bağlantı ve Euler karakteristiği hesaplanabilir (Teorem 5 sayesinde); Z₂ duvarının pariteli engel sınıfı olup olmadığı, ν = 4, 5, 6 hücre yapısında bakılacak ilk iştir.
5. **Bilgi.** Kod-boyutu = tasarruf kanunu (Bâb 4) sayım ufkunun ilk vakıasıdır.

## Bâb 7. Açık sualler (sıralı)

1. Taşma derinliği lemması (Bâb 5).
2. Tasarruf ≤ kod-boyutu: taşmasız kolda, ν − 1 − s(e) ≤ ν − ρ(e), ρ(e) = e'yi taşıyan en küçük iskelet parametre sayısı. ν = 4'te doğrudur (Teorem 8).
3. ν = 5 ve ν = 6 için Teorem 8'in karşılığı: s = 3 olan bağıntı aileleri.
4. Taşmalı ν = 4, s = 2 ailesinin tam sınıflandırması (23 bunlardandır).
