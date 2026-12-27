# Münâsebet usulü · mana öncelikli sistem (gaye, kayıt ve karar)

Kayıt: CLAUDE.md § 3-I 318 ve 319. `USUL.md` (hiperkenar temeli) silinmez; bu belge onun altına inen esas katmandır. Bu sürüm, padişahın § 3-I 319'daki düzeltmelerinden sonra yeniden yazılmıştır; nakzedilenler § 9'da.

## İçindekiler

- [0. Duruş](#b1)
- [1. Esas nesneler](#b2)
- [2. Gaye: kimin hâlinde, hangi değişkende](#b3)
  - [2-A. Taşıyıcı (iki)](#b4)
  - [2-B. Durum değişkeni (yedi) ve hasr dayanağı](#b5)
  - [2-C. Bayraklar (bölüntü iddiası yoktur)](#b6)
  - [2-D. Dolaylı gaye](#b7)
- [3. Kayıtlar: gayenin tersi](#b8)
- [4. Gerekçe yönü (sekiz)](#b9)
- [5. Kayıt alanları](#b10)
- [6. Sekiz durum nasıl taşınır](#b11)
- [7. Bütün metin için işleyiş](#b12)
- [8. Sayılar (`karar_denetle.py`)](#b13)
- [9. Nakz (3-I 179)](#b14)
- [10. Ezber için kullanım](#b15)
- [11. Açık sualler](#b16)
- [12. Üç makalenin gaye ağacına usul katkısı (CLAUDE.md § 3-I 332, 333)](#b17)
  - [12-A. Roberts 2012 (sual–cevap yapısı): ağacın iskeletine katkı, güçlü](#b18)
  - [12-B. Tsvilodub 2026 (karar problemi): ağırlık ve cevap biçimi, orta, henüz ölçülemez](#b19)
  - [12-C. Tsipidi 2024 (şaşırtıcılık ve yapı): katkı yöntemdir, ağaca henüz içerik katkısı yok](#b20)
  - [12-D. Sıra ve hüküm](#b21)
  - [12-E. Grosz–Sidner 1986'dan alınan formüller ve usule işlenişi (sayfa görüntüsünden okundu, CL 12(3): 175–204)](#b22)
  - [12-F. QUDEVAL, DCQA ve Riester'den usule işlenenler (sayfa görüntüsünden okundu; formüller `FORMUL_DEFTERI.md` § 2–4)](#b23)

<a id="b1"></a>
## 0. Duruş

"Yazar" bir **usul duruşudur**: metnin her yerinde "ne söylenmeli, neden burada, neden bu kadar" diye sormak için. Kur'ân Allah'ın kelâmıdır; gerekçeler murâd-ı ilâhî diye değil **hikmet ihtimali** diye yazılır ve her kararda katiyet derecesi bulunur. Allah'ın ihtiyacı yoktur; aşağıda "gaye" diye geçen şey her yerde **muhatabın hâlinde söz yoluyla kapatılmak istenen eksiktir** (eski ad: ihtiyaç; CLAUDE.md § 3-I 333). Bu devirde lafız ve yapı yazılmaz; yalnız ne anlatıldığının sebebi yazılır.

<a id="b2"></a>
## 1. Esas nesneler

| Nesne | Ne söyler |
|---|---|
| **Gaye** | Bir taşıyıcının hâlinde, hedef hâle göre eksik olan şey |
| **Kayıt** | Bir içeriği dışarıda tutan, azaltan ya da sıraya koyan sebep (gayenin tersi) |
| **Karar** | Hangi gayeyi hangi birim(ler)le, kayıtlara rağmen, neden şimdi, neden bu kadar kapattığı |

Münâsebet bunlardan türer: aynı gayeyi kapatanlar **eştir**; birinin kapattığı gaye öbürünün ön şartıysa **sıralıdır**; biri ötekinin doğurduğu gayeyi kapatıyorsa **cevaptır**.

<a id="b3"></a>
## 2. Gaye: kimin hâlinde, hangi değişkende

Gaye = bir **taşıyıcının** bir **durum değişkenindeki** boşluk. Söz yalnız birinin hâlini değiştirmeye hizmet edebilir; bu yüzden taşıyıcı ve değişken sorulur.

<a id="b4"></a>
### 2-A. Taşıyıcı (iki)

**Muhatap** (sözü alan; duyup aktaranlar dâhil) ya da **muhatap dışı** (başkaları, toplum, âlem). Üçüncüsü yoktur: bir varlık sözü alıyordur ya da almıyordur.

<a id="b5"></a>
### 2-B. Durum değişkeni (yedi) ve hasr dayanağı

| Değişken | Taşıyıcı | Ne eksik | Kur'ân'da aday misal (meal depodaki `ver.py` çıktısından okundu) |
|---|---|---|---|
| **tasavvur** | yalnız muhatap | Kavram yok | 101:1-3 "Nedir o kapı çalan? … bilir misin?" |
| **tasdik** | yalnız muhatap | Doğru sayma yok | 2:23 "şüpheye düşüyorsanız … benzeri bir sûre getirin" |
| **his** | yalnız muhatap | Duygu yok (korku, ümit, huzur, takdir) | 39:53 "ümit kesmeyin"; 93:1-3 "Rabbin seni bırakmadı" |
| **irade** | yalnız muhatap | Yönelme ve fiil yok | 2:43 "Namazı tam kılın, zekâtı verin" |
| **statü** | muhatap ya da muhatap dışı | Normatif konum yok (mesûliyet, hüccet, hak) | 4:165 "insanların … bir bahaneleri olmasın"; 4:2 "Yetimlere mallarını verin" |
| **celb-i menfaat** | ikisi de | Bir iyilik yok | 2:261 infakın karşılığı |
| **def-i mefsedet** | ikisi de | Bir kötülük var ya da yaklaşıyor | 66:6 "kendinizi … ateşten koruyun"; 83:1-6 tatfîf |

**Hasr (nefy–isbât), öncülleri açık:**
1. Muhatabın hâli ya zihnî ya zihnî değildir. Zihnî hâl **bilme · hissetme · isteme** üçlüsünden biridir (P1). Bilme ikiye ayrılır: kavram (tasavvur) ve hüküm (tasdik).
2. Zihnî olmayan hâl ya **normatif** (statü) ya **fiilî** (refah) olur (P2). Fiilî refahta eksik, ya bir iyiliğin yokluğudur ya bir kötülüğün varlığıdır; iyileştirme ya iyilik katar ya kötülük kaldırır (celb-i menfaat / def-i mefsedet).
3. Muhatap dışının zihnî hâline söz doğrudan ulaşmaz; ulaşıyorsa o kişi muhataptır. Dışarıya yalnız zihnî olmayan hâller kalır.

Zayıf noktalar: **P1** bir psikoloji öncülüdür (bilme–hissetme–isteme; tasavvufta Gazâlî'ye atfedilen ilim–hâl–amel üçlüsüyle örtüşür; bu atıf **aramada doğrulanamadı**, hafızadandır). **P2** ikili bir tanım hasrıdır. Dördüncü değişken gösterilirse eklenir, kayıt atılmaz (S-M3).

**Padişahın düzeltmesi (3-I 319):** his, tasavvur ve tasdikten bağımsızdır; tasdik etmeden hissedilir, tasavvur etmeden hissedilir. Bu yüzden türler arasında zorunlu sıra **teorem değildir**. Sıra yalnız gaye başına, `onkosul` olarak ve hipotez diye yazılır.

<a id="b6"></a>
### 2-C. Bayraklar (bölüntü iddiası yoktur)

| Bayrak | Değerler | Not |
|---|---|---|
| `ufuk` | dünya · ahiret (ikisi birden olabilir) | Ölümden önce/sonra: iki ihtimal |
| `kip` | yeni · hatırlatma · pekiştirme · düzeltme | **Açık liste**; hasır iddiası yoktur |
| `ilim_cinsi` | nazarî · amelî | Yalnız tasavvur ve tasdikte; nazarî = ne, amelî = ne yapılacak (İbn Sînâ'nın akıl ayrımı, § 4-I) |

<a id="b7"></a>
### 2-D. Dolaylı gaye

`ust` kenarı taşıyıcıyı ve değişkeni aşabilir. Padişahın misali (ahiret bilgisi → dünyada zulmü engellemek), 83:1-6'da **metnin kendi dizilişiyle** görünür (`ORNEK_83_DOLAYLI_GAYE.json`):

`W4` büyük günün tarifi (tasavvur) → `W3` diriltilmeye kanaat (tasdik) → `W2` haşyet (his) → `W1` vazgeçme (irade) → `W0` **başkalarının haksızlığa uğramaması** (def-i mefsedet, muhatap dışı).

Kök mesafesi 4. `W0`ın taşıyıcısı muhatap değildir; önceki sistem bu kökü taşıyamıyordu.

<a id="b8"></a>
## 3. Kayıtlar: gayenin tersi

Gayeler içeriği **çeker**; kayıtlar **sınırlar**. Karar ikisinin kesişimidir. Kayıt: `yon`, `etki`, `cumle`, `katiyet`.
- `etki` hasrı: karar üç şeyi belirler, bunlar da üçüdür: içerik girsin mi (`dahil-etmeme`), ne kadar (`miktar`), ne zaman ve nerede (`sira`).
- Misal: Fâtiha `KS1`: namazda her rekâtta okunan metin olarak sunulması (`sure.md` bunu "(rivayet)" diye işaretler) metni kısa tutar. Katiyet `rivayet-yoklanmadi`.

<a id="b9"></a>
## 4. Gerekçe yönü (sekiz)

Bir birimin burada bulunuşunun sebebi, sözün şu **unsurlarından** biriyle münasebetindedir:

| Yön | Unsur |
|---|---|
| `onceki`, `sonraki`, `butun` | Metin içi: öncesi, sonrası, bütünü |
| `mutekellim` | Söyleyen |
| `muhatap` | Sözü alanın iç hâli |
| `konu` | Hakkında söylenen hakikat |
| `vaziyet` | Sözün indiği somut durum: olay, kişi, zaman, mekân (sebeb-i nüzûl bunun rivayetli hâli) |
| `makam` | Söyleyen ile alanın konumu ve duruşu (Claude adaylığı) |
| `netice` | Sözün dünyada ve ahirette bıraktığı eser (sonrası) |

**Yön kümesi açık sicildir (3-I 320):** "hasr" iddiası geri alındı. Her yön `YON_SICILI.json`da tanımı, kaynağı ve durumuyla yazılır; yeni yön bulunursa tanımıyla eklenir, hiçbiri silinmez. Denetçi yalnız sicildeki `yon` yuvalı adları kabul eder.

**Ayrılan kavramlar (nakz: önceki sürümde vaziyet = makâm = muktezâ-yı hâl yazmıştım, yanlıştı):**

| Kavram | Yuvası | Durum |
|---|---|---|
| hâl | Ayrı yön değil; söyleyenin, muhatabın ve konunun **durumu** | Belâgat tarifinde teyitli |
| muktezâ-yı hâl | Unsur değil; gaye ile kararı bağlayan **gereklilik** (`neden_bu_kadar`, `neden şimdi`) | Teyitli |
| mutâbakat | Ölçü: karar durumun gereğine uyuyor mu (`kapanis_testi`) | Kısmen teyitli |
| vaziyet | Yön: somut olay, kişi, zaman, mekân | Kısmen teyitli |
| makâm | Yön adayı: konum ve duruş | Claude adaylığı; hâl ile farkı kaynakta bulunamadı |
| dâî, maksat | Gayenin kendisi, ayrıca açılmadı | Hafızadan, yoklanamadı |

Teyitli çekirdek: belâgat, sözün **söyleyenin, muhatabın ve dile getirilen şeyin durumuna** uygun söylenmesidir; meânî bunun ilmidir.

**Hocaların silsilesi (padişahın hayal meyal hatırası; aşağıdaki zincir Claude'un ADAYIDIR, yoklanmadı):** *sözün söyleyeni → muhatabı → vaziyeti → hâli → makâmı → dâîsi → maksadı → muktezâsı → o muktezâya mutâbakatı, sonra söz.* Bu zincir tam bir gaye→karar sorgusudur: ilk üçü yön, dâî ve maksat gaye, muktezâ karar bağı, mutâbakat ölçü. Zincirin hocalardaki tam sırası ve kelimeleri bulunamadı; padişah hatırlıyorsa düzeltir.

**Meânî ile ilişki (3-I 321, `MEANI_ILISKISI.md`):** meânî hâli girdi alır, birimi cümledir ve biçim sebebi üretir; gaye ağacı hâli kurar, birimi âyet–kısım–sûredir. Ağaç meânînin önünde durur. Meânîden alınanlar: gayede `hal_kaynagi` (zahir ya da farz), kararda `miktar` (icaz, musavat, itnab) ve `miktar_sebebi`. Söz edimi ve biçim sebepleri sonraki devrin işidir.

<a id="b10"></a>
## 5. Kayıt alanları

Şema sürüm 2'dir ve ayrı belgede tutulur: `SEMA_GAYE_AGACI.md`. Sürüm 1 alanları bâkîdir: gaye `id · tur · tasiyici · ufuk · kip · ilim_cinsi · seviye · icerik · kapanis_testi · ust · ayrisim · onkosul · dogan_karar · devir`; karar `id · gaye[] · karsilik[] · gerekce[] {yon, cumle, atif} · kisit[] · neden_bu_kadar · elenen[] · katiyet`; dosya `kapsam`, `kok_gaye`, `kisitlar`. Sürüm 2'nin eklediği alanlar gaye için `mevzu · sual · ust_bag · kifaye · alt_sira · sikler · hasr · oncul · capa`, karar için `odak · fon · mesele_disi · tekrar · paralel · isaret · daraltma · cevap_uygunlugu`.

<a id="b11"></a>
## 6. Sekiz durum nasıl taşınır

| # | Durum | Taşıyan |
|---|---|---|
| 1 | Üç ve çok üyenin birlikte taşıdığı bağ | Çok gayeli / çok karşılıklı karar (K02, K05, K07) |
| 2 | Bölüntü | `ayrisim: taksim` (I4 → I4a, I4b, I4c) |
| 3 | Yönsüz bağ | Birbirine `onkosul`u olmayan eş kararlar (K02, K03, K04) |
| 4 | Nakarat | Aynı gayenin birden çok kararla kapanması; şema taşır, **örnek 0** |
| 5 | Birim–bütün | Gaye ağacı ve gerekçe yönü `butun` |
| 6 | Bağın bağı | Karar–karar sıra ve doğurma (Fâtiha 10 zorunlu çift) |
| 7 | Metin dışı üye | Taşıyıcı `baskasi`, yönler `mutekellim`, `vaziyet`, `netice`; `devir` |
| 8 | Örtüşme | Bir karar birden çok gaye kapatır (K02: tasavvur + tasdik + his) |

<a id="b12"></a>
## 7. Bütün metin için işleyiş

1. **Mushaf:** kök gayeler yazılır (taşıyıcı muhatap ya da dışı; ufuk dünya/ahiret). Her sûrenin `kok_gaye` bunların altına bağlanır. Bağlanamayan sûre **yetim** sayılır.
2. **Sûre:** gaye aşağı deşilir (`ve`/`taksim`) kısım ve âyet seviyesine; her yaprağa karar.
3. **Sıra:** `onkosul` ve `dogan_karar`dan karar–karar sıra grafı; metindeki sıra bunun geçerli bir sıralaması olmak zorundadır. Geçerli sıralama sayısı > 1 ise sıra gayeyle zorunlu değildir, ek sebep aranır.
4. **Kapsam:** her âyet bir kararın karşılığıdır; değilse **sebepsiz âyet** (eksik gaye işareti).
5. **Kısım hududu:** gaye ağacından **aday olarak türetilir** ve `sure.md` kısımlarıyla yan yana tutulur. **Karar padişahındır** (henüz verilmedi); hiçbiri silinmez.
6. **Devir:** kapanmayan gaye sonraki sûreye açık gaye olarak geçer.
7. **Sonraki devir (bu devirde yapılmaz):** karşılığın lafzı ve yapısı kararın ifadesi olarak türetilir.

<a id="b13"></a>
## 8. Sayılar (`karar_denetle.py`)

**Fâtiha:** 21 gaye (tasavvur 10 · irade 6 · his 3 · tasdik 1 · celb-i menfaat 1), 8 karar, 7/7 âyet kapsandı, kapatılmamış yaprak 0, 1 kayıt, 3 elenen alternatif, 1 taksim, 1 devir. Gerekçe yönleri: önceki 5 · sonraki 4 · bütün 4 · muhatap 4 · konu 2 · mütekellim 1 · netice 2. Geçerli sıralama **12**, zorunlu çift 10.
- **Sıra bulgusu:** K02, K03, K04 (Rab · Rahmân-Rahîm · Mâlik) kendi aralarında gayeyle sıralanmamış; bu üçlünün sırasının sebebi **yazılı değil**. Ek sebep aranacak.
- **Kısım adayları (gaye ağacından):** 1:1-4 · 1:5 · 1:6-7. `sure.md` kısımları: 1-2 · 3-4 · 5-7. İkisi de duruyor.
- **Yeni:** üç his gayesi (takdir, ümit, haşyet) 1:2-1:4'ün tasavvur gayeleriyle aynı âyetlere biner; 1:6-1:7'nin tarif gayesi `amelî` ilimdir.

**83:1-6 (dolaylı gaye):** 6 gaye, 4 karar, 6/6 âyet kapsandı, kök mesafesi 4, muhatap dışı kök 1 (`W0`), geçerli sıralama 4 (83:1'in yeri gayeyle zorunlu değil: dikkat için başa konmuş, bu `muhatap` gerekçesidir).

**Ölçünün ayırt ettiği (3-B 27-B):** denetçi beş yanlış kaydı reddetti: sonra gelen gayeye "önceki" gerekçesi (1 hata), olmayan gayeye atıf (1), his gayesini muhatap dışına taşımak (1), tanımsız gerekçe yönü (1), 1:7'nin kararını silmek (4). `python3 karar_denetle.py --sinama` bunu tekrar koşturur. Bu turda kendi yazdığım iki kusur yakalandı: üst gayeye atıfta sıra denetiminin atlanması (kod düzeltildi) ve çocuklu gayede ayrışım alanının eksik bırakılması (veri düzeltildi).

<a id="b14"></a>
## 9. Nakz (3-I 179)

| Eski hüküm | Durum |
|---|---|
| "His tasavvura ve tasdike girer" (S-M1 okuması) | **Nakzedildi.** His ayrı değişkendir |
| "Tasavvur → tasdik → irade zorunlu sıradır" | **Nakzedildi.** Teorem değil, gaye başına hipotez |
| Üç türlü gaye (hasır iddiası) | **Genişledi:** yedi değişken, iki taşıyıcı |
| Altı gerekçe yönü | **Genişledi:** sekiz yön (`vaziyet`, `netice`) |
| Kısım sınırı `sure.md`ye göre | Karar bekler; ağaçtan türeyen aday yanına konuldu |
| Sekiz yönün hasr olduğu; vaziyet = makâm = muktezâ-yı hâl | **Nakzedildi (3-I 320).** Açık sicil; üç kavram ayrıldı |

<a id="b15"></a>
## 10. Ezber için kullanım

Fâtiha zinciri: *Kime yöneliyorum? → adı (1:1) → yapabilir mi, övülür mü (1:2) → verir mi, ümit var mı (1:3) → sonucu var mı, ciddiyet (1:4) → o hâlde kulluk ve yardım (1:5) → talep (1:6) → hangi yol, sınırıyla (1:7) → karşılığı nerede (2:2).* 83'te: *hesap şuuru olmayınca ölçü bozulur; haşyet, kanaat, tarif bu sırayla.* Her adım bir soru ve bir gayedir. Lafız ve yapı sonraki devirde bu sorulara cevap olarak türetilir.

<a id="b16"></a>
## 11. Açık sualler

- **Kısım hududu:** ağaç bitene kadar sorulmaz (3-I 320); her iki aday duruyor.
- **S-M3:** § 2-B'de dördüncü bir durum değişkeni var mı? Padişah "bazı gaye çeşitleri daha olabilir" dedi; haritadaki on geçerli hücrenin (4 zihnî × muhatap + 3 zihnî olmayan × iki taşıyıcı) her biri için en az bir aday bulundu (örnekler § 2-B'de; **statü × muhatap dışı** için 4:2, **celb-i menfaat × muhatap** için 2:261). Bu, hücrelerin var olduğunu gösterir; dördüncü değişkenin bulunmadığını **göstermez**.
- **S-M4:** Gazâlî'nin ilim–hâl–amel üçlüsü kaynaktan doğrulanmadı (P1'in tarihî dayanağı).
- İş kalemleri (sayı): nakarat örneği 0 (Rahmân ya da Mürselât gerekir); 113 sûrenin kök gayesi yazılmadı; besmele'nin Fâtiha âyeti sayılması ihtilaflıdır (hafızadan, yoklanmadı), 1:1 sayıldı.

<a id="b17"></a>
## 12. Üç makalenin gaye ağacına usul katkısı (CLAUDE.md § 3-I 332, 333)

Ölçü: katkı, ağaçta bugün **elle hükmedilen** bir şeyi tarife bağlıyorsa ya da **sınanabilir** kılıyorsa katkıdır. Gayenin tarifi: bir gaye bir **sualdir**; cevabı âyettedir (§ 3-I 332).

<a id="b18"></a>
### 12-A. Roberts 2012 (sual–cevap yapısı): ağacın iskeletine katkı, güçlü

| Ağaçta bugün elle olan | Roberts'tan gelen tarif | Sınanışı |
|---|---|---|
| `ust` kenarı (alt gaye, üst gayeye hizmet eder) | Birinci dayanak: Grosz–Sidner hâkimiyeti (alt maksadı gerçekleştirmek üst maksadın bir parçasını gerçekleştirmek için niyet edilmiştir). Roberts'ın alt sual stratejisi `Strat(q)` (iktiza (8), (9)) yalnız sualler bölüntü ise tarif verir; sualler çakışan ihtimallerse iktiza tutmaz (Groenendijk–Roelofsen). Bkz. `KAYNAK_ARAMA_NAZM_SOYLEM.md` § C | Her `ust` kenarı için "alt cevap üst sualı kısmen cevaplıyor mu" suali sorulur; cevaplamıyorsa kenar yanlıştır |
| `ayrisim: ve` / `taksim` | `ve`: üst sualın tam cevabı ancak bütün alt cevaplar gelince. `taksim`: q-şık kümesi (1): şıklar sualın bütün cevaplarıdır | `taksim` için "şıkların dışında cevap var mı" suali sorulur (I4: nimetliler / gazaba uğrayanlar / sapanlar) |
| `onkosul` (elle yazılı) | Sualin öncülü (26), (28): "Rab kimdir?" sualı bir Rab'bin bulunduğunu öncüller | `onkosul`, sualın öncülünden okunur; elle yazılan öncülle uyuşmazsa biri yanlıştır |
| "sebepsiz âyet" | Alâka (15): âyet, yığındaki bir sualın kısmî cevabı ya da yeni alt sual stratejisi değilse alakasızdır | `kapsam` denetimi buna bağlanır |
| Kısım adayı (şimdi `ust_cocuk` ile uydurma) | Sual yığını (10g-iii): sual yığına girer, cevaplanınca çıkar; yığın dibindeki sualin altında kalan âyetler bir kısımdır | Üçüncü kısım adayı çıkar; padişahın kısım kararına üç aday gider |
| `elenen`, `neden_bu_kadar` | Odak ve uygunluk (24)–(29): âyetin odağı sualın boşluğunu doldurur; "yalnız" alan daraltır (31)–(35) | 1:5'in "yalnız sana" daraltması `elenen`e q-şığın dışlanan şıkları olarak yazılır |

<a id="b19"></a>
### 12-B. Tsvilodub 2026 (karar problemi): ağırlık ve cevap biçimi, orta, henüz ölçülemez

- `G` = gayeler. Muhatabın hangi gayeye sahip olduğu belirsizdir; `P(g)` dağılımı vardır. Her cevap `r` için `U(g, r)` vardır. Cevap vermek mi, sual sormak mı sorusu beklenen pişmanlıkla verilir.
- Ağaca iki şey katar: (a) gayeler eşit değildir, `P(g)` ile ağırlıklanır; (b) `neden_bu_kadar` ve `miktar` (icaz, itnab), pişmanlığın eşiğe indiği en kısa cevaptır; istifhâmî âyetlerin (101:1) sual biçiminde gelmesi de "cevap" yerine "sual" seçilmesidir.
- Sınır: `P` ve `U` ölçülmedi. Gaye dağılımını dil modelinden okuyacak yol yoktur. Hüküm değil, **hipotez**.

<a id="b20"></a>
### 12-C. Tsipidi 2024 (şaşırtıcılık ve yapı): katkı yöntemdir, ağaca henüz içerik katkısı yok

- Bir yapı iddiası, bağımsız bir işareti (kelime şaşırtıcılığı) **öngörü artışıyla** (ΔMSE, sûre gruplu çapraz sınama) sınanır. Gaye ağacı için aynısı yapılır: ağaçtan türeyen sual-giriş ve sual-çıkış noktaları şaşırtıcılığa öngörü katıyor mu?
- Bugünkü sonuç **olumsuz**: elle kısım sınırları katmadı (`zemin/SONUC.md`). Ağaçtan türeyen sınırlar denenmedi; gaye ağacı yalnız Fâtiha (7 âyet) ve 83:1-6 için var, bu sınama için küçüktür. En az yirmi sûrelik ağaç gerekir.

<a id="b21"></a>
### 12-D. Sıra ve hüküm

1. Roberts katkısı **kodlanabilir**: `karar_denetle.py`'ye `ust` için kısmî-cevap şartı, `taksim` için tamlık sualı, `onkosul` için öncül okuması eklenir. Bu üçü, bugün elle yazılı olan şeyi sualle kurar; cevabı Kur'ân verir (§ 3-I 332).
2. Tsvilodub ancak `P(g)` ölçülebilirse girer; o zamana kadar hipotez olarak durur.
3. Tsipidi yöntemi, ağaç genişleyince (≥ 20 sûre) uygulanır.
4. Bu bölüm bir **teklifdir**; hükmü padişah verir. Roberts satırlarının her biri ayrı sınanıncaya kadar "katkı var" demek erkendir.

<a id="b22"></a>
### 12-E. Grosz–Sidner 1986'dan alınan formüller ve usule işlenişi (sayfa görüntüsünden okundu, CL 12(3): 175–204)

| # | Formül (sayfa) | Usulde yeri |
| :-- | :-- | :-- |
| G1 | Maksat: `Murâd eder(Mütekellim, Tasdik eder(Muhatap, Kazıyye))` (s. 199); yaptırma hâli `Murâd eder(Mütekellim, Murâd eder(Muhatap, İcra eder(Fiil)))` (s. 201) | **Gaye düğümünün yazılışı:** `Murâd eder(Mütekellim, Hâl(Muhatap, Mevzu))`; hâl, tasdik eder (tasdik), murâd eder ve icra eder (irade) ya da tanır (tasavvur; s. 179 liste, madde 4–5) olur. G&S listesinde **his yoktur**; his bizim eklememizdir (padişahın § 3-I 319 hükmü) ve G&S dışıdır |
| G2 | Hâkimiyet: DSP₁ kısmen DSP₂'yi tatmin eder ⇒ `DSP₂ DOM DSP₁`. Tatmin-önceliği: `DSP₁ SP DSP₂` ⇔ DSP₁ evvel tatmin edilmelidir (s. 179) | `ust` = `DOM`, `onkosul` = `SP`. Kenar türleri bu iki ilişkidir; RST türleri **ilkel değildir** (s. 202, § 7.4: retorik ilişkiler `supports`, `generates`, `DOM`, `SP` bileşimine çevrilebilir) |
| G3 | İnanç hâli: her bir delil için `Murâd eder(Mütekellim, Tasdik eder(Muhatap, Kazıyye) ve Tasdik eder(Muhatap, Delil) ve Tasdik eder(Muhatap, Teyid eder(Kazıyye, Deliller Mecmuu)))` (s. 200; tam yazılış `FORMUL_DEFTERI.md` F3) | Tasdik gayesinin altındaki tasdik gayeleri: `taksim` değil `ve`: çocuklar **birlikte** üst önermeyi destekler; tek tek iktiza etmeleri şart değildir |
| G4 | İnanç hâlinde denklik: `[Murâd eder(Söyleyen, Tasdik eder(Dinleyen, Kazıyye)) ve Murâd eder(Söyleyen, Tasdik eder(Dinleyen, Delil)) ve Tasdik eder(Söyleyen, Teyid eder(Kazıyye, Deliller Mecmuu))] ⟺ Hâkimdir(Murâd eder(Söyleyen, Tasdik eder(Dinleyen, Kazıyye)), Murâd eder(Söyleyen, Tasdik eder(Dinleyen, Delil)))` (s. 200; `FORMUL_DEFTERI.md` F4) | `ust` kenarı **iki yönde** sınanır: içerikten teyid bulunursa hâkimiyet bulunur; hâkimiyet kurulmuşsa içerikte teyid aranır |
| G5 | Yaptırma hâlinde kuruluş ve denklik: `Murâd eder(Mütekellim, Murâd eder(Muhatap, İcra eder(Fiil))) ve Murâd eder(Muhatap, İcra eder(Cüz-i Fiil)) ve Tasdik eder(Muhatap, Tasdik eder(Mütekellim, Tevlid eder(Fiil, Cüzler Mecmuu)))`; denkliği hâkimiyetle (s. 201; `FORMUL_DEFTERI.md` F5, F6) | İrade gayesinin altındaki irade gayeleri; tevlid kısmîdir (tek cüz-i fiil yetmez; cüzlerin hepsi ve muhatabın bilebileceği diğerleri fiili doğurur) |
| G6 | **Söylem kifayeti:** mütekellim, söylemin kendi bildiği ve muhatabın bildiği/edinebileceği başka bilgiyle birlikte maksada **yeteceğine** inanır; niyet ağacı tam olmak zorunda değildir (s. 200) | Denetçi **çocukların üst gayeyi tam kapatmasını istemez**; eksik çocuk "açık yaprak" sayılmaz. Bugünkü `kapatilmamis_yaprak` ölçüsü yaprağa bakar, eksik kardeşe bakmaz; bu doğrudur |
| G7 | Yığın işlemleri (s. 180, 196–198): **itme** (yeni DSP öndekine hâkimiyetle bağlı), **çıkarma** (üst hâkime dönüş), **tamamlama**; **sağ sınır:** yeni DSP yalnız yığındaki DSP'lerce hâkim olunabilir | `karar_denetle.py` `yigin_islemleri`: Fâtiha 8 itme, 7 çıkarma, 0 kesinti, derinlik 2; 83:1-6 4 itme, 2 çıkarma, 0 kesinti, derinlik 3. Ayırt etme sınaması: hâkimi silinen gaye `kesinti` doğurur (0 → 1) |
| G8 | **Kesinti türleri** (s. 192–195): *sert kesinti* (DSP hiçbir öndekince hâkim ya da SP edilmez), *flashback* (kesilenin SP'si, bir başkasınca hâkim), *digresyon* (kesinti + iki tarafta salient bir varlık) | Ağaçta `kesinti` ve `geri_donus_kesintisi` olarak sayılır; Kur'ân'da istitrâd ve ibtidâ-i cedîd ayrımına **aday** (yoklanmadı) |
| G9 | **İşaret edatları** (Şekil 12, s. 198): itme `now, next, that reminds me, and, but`; çıkarma `anyway, but anyway, in any case, now back to`; tamamlama `the end, ok, fine`; SP `in the first place, first, second, finally, moreover`; yeni hâkimiyet `for example, to wit, therefore` | Arapça işaret edatı sicili (`yes'elûneke`, `kul`, `ve iz`, `yâ eyyühe'n-nâs`, `fe`, `summe`…) bu şekle göre kurulur; hangi edatın hangi işleme düştüğü Kur'ân'dan sınanacaktır (**aday**) |
| G10 | **Belirleme ≠ tanıma** (s. 179, 190): niyet ağacı evvelden yoktur, söylem ilerledikçe kurulur; DSP'nin birinci bileşeni sonda belirebilir; kısmî bilgi yetişir | Sınama usulü: Fâtiha'yı âyet âyet okuyup her adımda kalan gaye uzayını sorma (artımlı tanıma); 1:6'nın belirsizliği 1:7'de çözülür |
| G11 | DSP açık uçludur, sonlu liste yoktur (s. 179) | CLAUDE.md § 3-I 114-B (cins listelenmez) ile uyumlu; yedi durum değişkeni hasrı ayrı bir iddiadır (içerik değil, değişken hasrı) |

**Sınır:** G&S yalnız saf inanç ya da saf eylem hâlini ele alır; karışık hâli "ek araştırma ister" der (s. 200). Bizim ağaçtaki karışık kenarlar (his, tasavvur, tasdikin irade gayesi altında olması) G&S dışıdır: Fâtiha'da 7, 83:1-6'da 3 kenar (`karisik_ust_kenar`).

<a id="b23"></a>
### 12-F. QUDEVAL, DCQA ve Riester'den usule işlenenler (sayfa görüntüsünden okundu; formüller `FORMUL_DEFTERI.md` § 2–4)

| # | Alınan | Usulde yeri | Durum |
| :-- | :-- | :-- | :-- |
| 1 | Her gaye bir **zımnî sual**dir (Riester); ağaç **sıkı biçimde** okunur: sual düğümleri ara, âyetler yaprak, yapraklar soldan sağa mushaf sırası (T5) | `FATIHA_KARARLAR.json`'da her gayenin `sual` alanı vardır (21 gaye). Yaprak sırasının mushaf sırası olması `karar_denetle.py`nin sıra denetimidir (Fâtiha'da geçerli sıralama 12, zorunlu çift 10) | yapıldı |
| 2 | **Sual Verilmişliği** (K2) ve **Azamî Sual Göndermesi** (K3): sual yalnız verilmiş malzemeden kurulur; cevaptaki verilmiş malzeme sualde görünür | `sual_denetle.py`: sualin içerik kelimelerini önceki âyetlerin mealinde ve kök gayenin sualinde arar; yalnız cevap âyetinde bulunanı **cevap sızıntısı**, hiçbir yerde bulunmayanı **uydurma** sayar (QUDEVAL Q4). Fâtiha, 21 gaye: **yeni mefhum yok 7 · cevap sızıntısı 5 · uydurma 9** | yapıldı; kaba kök eşleştirmesi (ilk dört harf) |
| 3 | **Çıpa alâkası** (QUDEVAL Q5) | Sualin kelimelerinin hemen önceki âyetin mealinde bulunma nispeti: tam 4 · kısmen 13 · dayanmaz 4 | yapıldı; "en büyük isim öbeği" yerine bütün içerik kelimeleri kullanıldı |
| 4 | **Köke dönüş** (K4): gelen sual en alçak öncülünün sağına, fakat mümkün olduğu kadar yukarı bağlanır | `yigin_islemleri` itme ve çıkarmayı sayar; "mümkün olduğu kadar yukarı" şartının sınaması **yazılmadı** (verilmiş malzemeyi gösteren bir tarif gerekir) | yarım: sayı var, şart yok |
| 5 | **Alt sual iktiza etmeyebilir** (T3, Riester) | `ust` kenarının dayanağı hâkimiyettir (G&S, § 12-E); sualler iktiza ile bağlı olmak zorunda değildir. Aynı sual kümesine karşı kapalılık şartı aranmaz | yazıldı |
| 6 | **Söylem bağı = sual şablonu** (T4): açıklama = "neden", ayrıntı = "…hakkında ne", koordine = paralel kardeş sual | Kenar türü için aday: `ust` kenarına `sual_turu` alanı (neden · hakkında ne · paralel). Bugün kenarlar türsüz | yazılmadı (teklif) |
| 7 | **Mesele dışı malzeme** (T2): cevaptan çıkarılınca cevap olarak kalan yeni ifade ayrı alt sualin odağıdır | Fâtiha'da 1:7'nin "gazaba uğrayanlar … sapıtanlar" kısmı ile 1:3'ün "Rahmân ve Rahîm" tekrarı bu sınıfa aday | sınanmadı |
| 8 | **DCQA taban ve üst sınırı** | Cevabı hep "sonraki âyet" saymak taban (%40); insanın cevap bulması %72,2; aynı âyet için iki insanın yazdığı suallerin dörtte ikisi benzer: tek "doğru sual" aranmaz | `zemin/alaka.py` S yönü: ilk sualler 4/15 (MRR 0,431); Riester kaidelerine göre yeniden yazılanlar **6/15 (MRR 0,550)**, tesadüf 1,88/15 ve MRR 0,34 (`zemin/SONUC.md`) |
| 9 | **Sual kalitesi dört ölçü** (QUDEVAL Q3): dil · cevap uygunluğu · verilmişlik · çıpa alâkası; ilâve kusur olarak tekrar ve fazla umumîlik | 2 ve 3 kural tabanlıdır; cevap uygunluğu modelle ölçülür (`zemin/alaka.py` S yönü); dil kalitesi ve fazla umumîlik **elle** kalır | kısmen |
