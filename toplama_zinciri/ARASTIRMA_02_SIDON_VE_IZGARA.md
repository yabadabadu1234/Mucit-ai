# TOPLAMA ZİNCİRİ ARAŞTIRMASI -- İKİNCİ DEFTER

Her bâb bir suâlin cevabıdır (F 3-I 419). Birinci defterin tarifleri aynen kullanılır (t-zinciri, S, A, D, w, taşmasız kol). Bu defterde "taşmasız" demek, çıkışın N'in ikili yazılışının kendisi olması demektir; o kolda s = A + w'dir.

## Bâb 1. ν = 5 iken taşmasız kolda s = 3 olması neye bağlıdır?

Teorem 9. N'in ikili yazılışı beş bittir ve üsleri E = {e₁ > … > e₅} ise, taşmasız kolda s(N) = 3 ⇔ E'nin dört elemanı e_i + e_l = e_j + e_k (dört indis farklı) bağıntısını sağlar. Aksi hâlde taşmasız kolda s = 4'tür.

İspat. Alt hudut A ≥ ⌈log₂5⌉ = 3 olduğundan s = 3 ancak A = 3 ve w = 0 ile olur; w = 0, her derece seviyesinde tek kaydırma düğümü demektir. Üç toplama X₁, X₂, X₃'tür (X₃ çıkıştır; sondaki kaydırmalar bütün üsleri aynı miktar öteler). Kaydırılan (omurgayı çeviren) toplamaların sayısına göre bölünür.

- Hiç toplama kaydırılmıyorsa omurga saf kuvvetlerdir ve çıkış en çok dört terimlidir.
- X₁ kaydırılıyor, X₂ kaydırılmıyorsa: X₁ = t^a + t^b, omurga t^jX₁ (0 ≤ j ≤ k). Beş terim ancak X₃ = (t^k + t^j)X₁ + t^c (c ≤ a) ile çıkar: dört nokta bir paralelkenardır, beşinci nokta serbesttir.
- X₂ kaydırılıyor, X₁ kaydırılmıyorsa: X₂ = X₁ + t^i veya t^a + X₁ ve X₃ = t^kX₂ + X₁ ile beş terim çıkar. İki hâlde de {t^k·(…)} ile {…} aynı fark çiftini taşır; yine bir paralelkenar ve bir serbest nokta.
- İkisi de kaydırılıyorsa: (α) X₂ = t^{k₁}X₁ + t^i ile X₃ = t^{k₂}X₂ + t^jX₁ beş terim verir, (β) X₂ = (t^{k₁} + t^j)X₁ ile X₃ = t^{k₂}X₂ + t^i beş terim verir; ikisinde de paralelkenar vardır.

Tersine, bir paralelkenar ve beşinci bir noktası olan her beşlinin hepsi bu biçimlerin birine konabilir: paralelkenar {b + {0, U, V, U+V}} ve serbest nokta q için, q > tepe ise (X₂ kaydırılan hâl); q ≤ b + max(U,V) ise (X₁ kaydırılan hâl, j = 0); V ≤ q ≤ tepe ise (X₂ kaydırılan hâl, X₂ = X₁ + t^i, i = q − V) kullanılır; bu üç aralık [0, ∞)'yi örter. ∎

## Bâb 2. Bu bağıntı bir tanıdık mefhumdur: Sidon kümesi

E kümesinde iki farklı çiftin toplamı bir olmuyorsa E bir **Sidon kümesidir**. ν = 4 için e₁ + e₄ = e₂ + e₃ bağıntısı, E'nin Sidon olmamasının yegâne şeklidir (Birinci Defter, Teorem 8). Neticeler:

Netice 10. ν ∈ {4, 5} iken taşmasız kolda **s = ν − 1 ⇔ E bir Sidon kümesidir**; Sidon değilse s = ν − 2'dir. (ν = 4: s ∈ {2,3}; ν = 5: s ∈ {3,4}.)

Sayım. Bir aralık [0, M] içinden ν eleman rastgele alınınca, Sidon olmama ihtimali en çok C(ν,2)²/M mertebesindedir; yani sabit ν için Sidon olmama yoğunluğu M büyüdükçe sıfıra gider. Taşmasız kolda bu, hemen hemen bütün N için s = ν − 1 demektir; taşmalı kolun bu cümleye bir katkısı olup olmadığı Birinci Defter'in açık lemmasına bağlıdır.

## Bâb 3. ν = 6 ve ν = 8 iken tam tasarruf kimde vardır?

Teorem 11. Taşmasız kolda, A = 3 iken terim sayısı ν ∈ {4, 5, 6, 8} olabilir; ν = 7 olamaz. ν = 6 ve s = 3 ⇔ E = E₁ + E₂ (|E₁| = 2, |E₂| = 3, toplam doğrudan: 6 farklı eleman). ν = 8 ve s = 3 ⇔ E = {0,g₁} + {0,g₂} + {0,g₃} (küp, 8 farklı eleman).

İspat. Teorem 9'daki üç toplamalı iskeletlerin altı terimli çıkışları: (t^k + t^j + 1)X₁ ve (t^{k₂} + t^j)(t^{k₁}X₁ + t^i); her ikisi iki terimli çarpan ile üç terimli çarpanın çarpımıdır; ve üç terimli çarpan keyfî bir üçlüdür (a − b = x − y ve i ≤ a şartları b yeterince büyük seçilerek sağlanır). Sekiz terimli çıkış (t^{k₂} + t^j)(t^{k₁} + t^{j'})(t^a + t^b)'dir. Yedi terim, sekiz terimli çıkışta bir katsayı ikiye çıkarak taşma doğmasıyla olur; bu taşmasız kolun dışındadır. ∎

Alt hudutla birlikte: ν = 6, 8 iken bu aileler ℓ = λ + ⌈log₂ν⌉ hududuna tam olarak erişen ailelerdir (taşmasız kolda).

## Bâb 4. Bu üç teoremin ortak çatısı nedir?

Her teoremde s = A (israfsız), ve A toplama düğümlü iskeletlerin ürettiği üs kümeleri şu **dilbilgisinden** çıkar:

- E ::= {0}
- E ::= E₁ ∪ (E₂ + g)  (bir toplama; g ≥ 0 kaydırma miktarı)
- Kaydırma toplamı derecede çakışır: omurgada her seviyede bir kaydırma.

Bu, bir "birleştirme ve öteleme" programıdır; A, onun birleştirme sayısıdır. Teorem 9–11 şunu gösterir: A = 2, 3 için bu dilbilgisinin ürettiği kümeler, **toplamsal yapılı** kümelerdir (paralelkenar, ızgara, küp). Sidon kümeleri ise bu dilbilgisinin en pahalı (A = ν − 1) hâlidir.

Netice: taşmasız kolun tasarruf sorusu, toplamsal kombinatorikte (Freiman, Sidon, Green-Tao'nun yapı-rastgelelik ayrımı) bilinen bir sorunun cinsinden yazılmıştır: **E kümesi hangi en kısa birleştirme-öteleme programıyla elde edilir.** Alt hudut (A ≥ ⌈log₂ν⌉) bu dilde "toplamsal enerji" ve "Sidon-dışı çift sayısı"nın bir sayma ölçüsüdür.

## Bâb 5. Sıradaki sualler

1. ν = 6, 7, 8, 9 için s = 4'ün taşmasız kolda tam sınıflandırması (A = 4 iskeletleri). Beklenen yapı: bir paralelkenar ve bir küp-parçası içeren kümeler; sayımın sonucu Sidon-dışı çift sayısına bağlanır.
2. Taşma derinliği lemması (Birinci Defter, Bâb 5): taşmalı kolun kümelenme yapısına indirgenmesi.
3. A = 4 için iskelet sayısının (tip adedi) hesabı: bunun sıkı bir formülü varsa, s ≤ s₀ kümesinin hücre sayısı s₀'ın bir fonksiyonu olarak yazılır.
