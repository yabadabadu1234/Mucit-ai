# Kök kaideleri defteri

Bu işe has kaideler (CLAUDE.md F 3-I 400 gereği buraya taşındı; metinler aynen, hiçbiri silinmedi)

Buradaki kaidelerin hepsi padişah emridir. Her kaidede önce hulâsa, varsa nakz kaydı ve padişahın sözü, sonra numaralı hükümler gelir; metinler aynen durur, yalnız tertip değişmiştir. Bir kaideye sonradan dokunan kaideler, altındaki "Sonradan dokunan" satırında gösterilir. Numaralar Emirnâme'deki (CLAUDE.md § 3-I) gösterici satırlarla aynıdır; aradaki boş numaralar Emirnâme'de yahut `ANLIK_KAIDELER_ARSIVI.md` dosyasındadır.

## Fihrist

| Bâb | Kaideler |
| :-- | :-- |
| 1. [Kelime meâli, münâsebet usulü ve kaynak okuma](#bab-1) | 316–337 (18 kaide) |
| 2. [Etimoloji yazıcısı, kelime cetveli ve müştak şablonu](#bab-2) | 339–355 (17 kaide) |
| 3. [Zübde temsil formatı](#bab-3) | 356–358 (3 kaide) |
| 4. [İştikak motoru](#bab-4) | 359–366 (8 kaide) |
| 5. [Kelime kaydı ve lügat kaynakları](#bab-5) | 367–377 (11 kaide) |
| 6. [Mushaf dizgisi ve münâsebet hendesesi](#bab-6) | 406–411 (6 kaide) |
| 7. [Kavram uzayı ve kök kitabı](#bab-7) | 412–414 (3 kaide) |
| 8. [Kök sayfası, suâl ve cevap düzeni, iş bölüşümü](#bab-8) | 416–428 (11 kaide) |
| 9. [Klasör nizamı](#bab-9) | 431 (1 kaide) |

<a id="bab-1"></a>
## 1. Kelime meâli, münâsebet usulü ve kaynak okuma

<a id="k316"></a>
### 316 · Kelime meâlli Kur'ân'da blok Türkçesi

**Hulâsa:** KELİME MEALLİ KUR'ÂN: BLOK TÜRKÇESİ KURALLARI

**Padişah:** "Türkçe mealleri de sağdan sola diz, satırın altında hemen meal olsun, ayet iki ve daha fazla satırdan mürekkepse meal en aşağı blok olarak konmasın, bir Arapça bir Türkçe şeklinde dizi olarak gitsin"; "Blok Hocalığı (Semantic Chunking)"; "İşte o Kitap 'ki' diyeceksin. 'Onlar ki iman ederler gayba' ve 've kılarlar dosdoğru olarak namazı' diyeceksin. 'Artırdı Allah da o hastalığı' diyeceksin. Diğerleri çok doğru"; "Sadece bu tip vaziyetlerde sıraya riayet etmeyip kendilerinden başkasını diyerek esasen önde olan illayı artta tercüme edelim, bu istisna"

(1) **Yerleşim:** her blok bir sütundur; üstte Arapça öbek, **hemen altında** Türkçesi; sütunlar **sağdan sola** (Arapça sırası) dizilir, satır dolunca alt satıra geçer; çok satırlı âyette meal en alta tek blok olarak konmaz.

(2) **Öbek bütünlüğü:** kelime kelime parçalamak yasak; renkli kutu tek kelimeyi değil anlam öbeğini sarar; Türkçe akıcı olmalı, kırık makine çevirisi ("O ki olan", "dinin hepsi üzerine", "hoşlanmasa müşrikler") kabul edilmez; sadakat Arapçaya değil **manaya** sadakattir.

(3) **Sıra:** blok sırası Arapça sırasında kalır; **blok içinde de Türkçe Arapça kelime sırasını izler** (fiil önde, fail ve mef'ûl arkadan: "iman ederler gayba", "kılarlar dosdoğru olarak namazı", "artırdı Allah da o hastalığı"); devrik Türkçe hata değil belagattır (padişahın seçtiği cevap: "blok sırası Arapça sırasında kalmalıdır"). Cümle/haber bağı gerekiyorsa "ki" ile kurulur ("İşte o Kitap ki,").

(4) **İSTİSNA (hasr/istisna `mâ … illâ`):** burada Arapça sıraya **uyulmaz**; öndeki `illâ` Türkçede **arkada** tercüme edilir: `وَمَا يَخْدَعُونَ إِلَّآ أَنفُسَهُمْ` → "aldatmazlar **kendilerinden başkasını**" (padişahın örneği 2:9). Bu istisna yalnız bu kalıba hastır; başka yerde sıra bozulmaz.

(5) **Ajan usulü:** ajana rapor değil **iş** verilir; her âyetin blok Türkçesi akıcı olmadan sûre teslim edilmez; "eksik: tümü" diye bırakmak, kural tartışmak yasak.

(6) **MÜHÜR (padişah: "bakara suresinin o 10 ayetini mühürle dedim"):** Bakara 1-10 blok tercümesi, yukarıdaki kurallarla ve istisnayla (2:9 "kendilerinden başkasını"), **mühürlü örnektir**: `kuran_hikmetleri/eser/usul_denemeleri/BAKARA_1-10_MUHUR.json` (10 âyet, 40 blok). Ajanlar bu dosyayı örnek alır; Türkçe bu kalitenin altına inmez.

(7) Çıkarım (padişahın sözü değil): "ancak" önerisi (4)'teki ifadeyle yer değiştirmiş sayılır. **Nakz (3-I 179):** bu satırın önceki sürümündeki "2:3 ve 2:9 zayıf yerler, padişah onay vermedi" kaydı, padişahın mühür emriyle kalktı; bu iki yer örnekte olduğu gibi mühürlüdür. **Sonra (padişah: "2:3 ve 2:9'daki zayıflığı gider"):** iki yer giderildi: 2:3 üçüncü blok **"ve onları rızıklandırdığımız şeyden harcarlar."** (padişah: "daha iyi burası için"; önce "ve ondan ki rızıklandırdık onları, harcarlar." idi, o nakzedildi); 2:9 ikinci blok "ve iman edenleri;" (kırık "onları ki iman ettiler" kalktı). Dosya buna göre güncellendi; "mühürlüdür" ifadesi güncel metin içindir

<a id="k317"></a>
### 317 · Münâsebet kaydı okla sınırlanmaz

**Hulâsa:** MÜNÂSEBET KAYIT STANDARDI OKLA SINIRLANAMAZ; KÜMENİN HUDUDU KABUL ŞARTIYLA ÇİZİLİR, ELEMANIN NEVİ YÜZÜNDEN DIŞLANMAZ; USUL DAHA SAĞLAM TEMELE OTURTULACAK

**Padişah:** "veri standardının bu haliyle hudutlayıcı olacağını tahmin ediyorum, hudutlu olması elbette gerek, kümenin hududu belli olmalı lakin kümenin içine girebilecek elemanı da sırf farklı nevi diye dışlamamalı. Mesela ok diyoruz, her münasebet sadece okla açıklanabilir mi? Hipergraf mantığında düşünürsek … dışarıda bıraktığı bir münasebet çeşidi var mı yok mu tereddüt içindeyim. Usulü daha sağlam bir temele oturtmanı istiyorum"; yapıştırılan makale metodolojisi başka bir yapay zekânın metnidir, padişahın sözü değildir

(1) Münâsebet kaydı **hiperkenardır** (üyeler ve rolleri); ok yalnız iki üyeli, yönlü özel hâldir, tür değildir.

(2) Hudut **kabul şartıdır** (iz · yıkan şart · katiyet derecesi); zayıf bağ silinmez, derecesi yazılır.

(3) Bağ cinsi kapalı liste değildir; rol imzasından türer.

(4) Yapıştırılan metindeki atıf ve misaller yoklanmadan hüküm sayılmaz. Çalışma: `kuran_hikmetleri/munasebet_usulu/`

<a id="k318"></a>
### 318 · Sekiz durumu taşıyan mana öncelikli sistem

**Hulâsa:** SEKİZ DURUMU TAŞIYACAK SİSTEM; YAZAR DURUŞUYLA MANA ÖNCELİKLİ; BU İLK DEVİRDE YALNIZ "NE ANLATILACAĞINA NASIL KARAR VERİLDİĞİ", TÜM METİN İÇİN; LAFIZ VE YAPI SONRAKİ TURLAR; EZBERDE MAHİYETTEN LAFZI CANLANDIRMAK

**Padişah:** "Ok'un taşıyamadığı sekiz durum. Üç ve daha çok üyenin birlikte taşıdığı bağlar, bölüntüler, yönsüz bağlar, nakaratlar, birim–bütün, bağın bağı, metin dışı üye ve örtüşen kümeler. İşte bunları taşıyabilecek farklı bir sistem geliştirmeni istiyorum. Ve de kendini bir yazar olarak hayal ederek evvela nerede ne anlatman gerektiğini belirlemen gerekir, dolayısıyla manaya öncelik vermen gerekir, mana hakkındaki tercihlerin sebepleri ortaya çıkarsa geri kalan çorap söküğü gibi gelir, başka turlarda halledilir lakin usulü ortaya koyduğumuz bu ilk devirde sadece ne anlatılacağına nasıl karar verildiğini ortaya çıkarmalıyız tüm metin hakkında. Benim de zaten ezber yaparken aradığım bu, mahiyeti kafamda sökersem onu ortaya çıkaracak lafızları yapıları ezber anında kafamda canlandırabilirim."

(1) Sistemin esas nesnesi bağ değil **ihtiyaç ve karardır**; bağ (münâsebet) bunlardan **türer**.

(2) Bu devirde lafız ve yapı yazılmaz; yalnız ne anlatıldığının sebebi yazılır.

(3) Kapsam tüm metindir (Mushaf → sûre → kısım → âyet).

(4) Çıkarım (padişahın sözü değil): "yazar" bir **usul duruşudur**; Kur'ân Allah'ın kelâmıdır, gerekçeler murâd-ı ilâhî diye değil **hikmet ihtimali** diye yazılır ve katiyet derecesi taşır. Çalışma: `kuran_hikmetleri/munasebet_usulu/USUL_MANA_ONCELIKLI.md`

*Sonradan dokunan:* [319](#k319)

<a id="k319"></a>
### 319 · His ayrı bir ihtiyaç türüdür

**Hulâsa:** HİS AYRI İHTİYAÇ TÜRÜDÜR · BAŞKA İHTİYAÇ ÇEŞİTLERİ DE VAR, NEREDE OLDUKLARI BULUNACAK; DOLAYLI GAYE ALTILIYA GİRMİYOR; KISIM HUDUDU İÇİN İHTİYAÇ AĞACI HENÜZ KARARA BAĞLANMADI

**Nakz kaydı:** NAKZ 3-I 179: F 3-I 318 çalışmasındaki "his tasavvur ve tasdike girer" okuması ve "irade tasdike muhtaçtır" zorunluluğu

**Padişah:** "Tasavvur zihinle alakalıdır, tasdik ise zihnin onu kabul etmesidir, tasdik etmeden de hissedebilir, tasavvur etmeden de hissedebilirsin, ayrı bir ihtiyaç türüdür. Eğer ihtiyaç ağacını düzgün yapabilirsek kısım hudutlarını ona göre belirlemeyi düşünüyorum ama henüz karar vermedim. Ve de bazı ihtiyaç çeşitleri daha olabilir, direk bu isimlerde elbette olmaz lakin sen bul işte neredeler. Mesela ahiretin aktarılmasında bir gaye dolaylı olarak dünyada haksızlıkları zulümleri engellemek olabilir. Bu senin altılıya giremiyor maalesef"

(1) **His** tasavvur ve tasdikten bağımsız ayrı ihtiyaç türüdür; sebep-sonuç zorunluluğu (his, irade, tasdik arasında) türler arasında **hüküm olarak yazılmaz**, ihtiyaç başına ayrıca ve hipotez diye yazılır.

(2) Aranan: ihtiyaç çeşitlerinin **bulunduğu yerlerin haritası**; adlar önemli değildir.

(3) Padişahın verdiği **dolaylı gaye** misali (ahiret bilgisi → dünyada zulmü engellemek) gerekçe yönleri altılısına giremedi; yön kümesi genişler.

(4) **Kısım hududu kararı bekler:** `sure.md` kısımları da, ihtiyaç ağacından türeyen aday hudutlar da yan yana tutulur, biri silinmez.

(5) Çıkarım (padişahın sözü değil): "altılı" = gerekçe yönleri (önceki · sonraki · bütün · mütekellim · muhatap · konu). Çalışma: `kuran_hikmetleri/munasebet_usulu/USUL_MANA_ONCELIKLI.md`

*Sonradan dokunan:* [320](#k320)

<a id="k320"></a>
### 320 · Kısım hududu ihtiyaç ağacı bitince sorulur

**Hulâsa:** KISIM HUDUDU YALNIZ İHTİYAÇ AĞACI BİTİNCE SORULUR · VAZİYET, MAKÂM, MUKTEZÂ-YI HÂL AYNI ŞEY DEĞİLDİR, YANLARINA EKLENECEK ÇOK CİNS VARDIR; HOCALARIN "SÖZÜN MAKAMI, MUKTEZASI…" DİYE SIFAT SİLSİLESİ KURUP SÖZE DEVAM ETMELERİ ARANIR

**Nakz kaydı:** NAKZ 3-I 319 (4)'ün soru kanadı: sorup durmak yasak

**Padişah:** "Kısım hududunu sorup durma gerizekalı, ağaç ne zaman biterse o zaman sorarsın. vaziyet, makâm, muktezâ-yı hâl. Bence bunlar aynı şeyler değil ve bunların yanına eklenebilecek birçok cins var, çünkü hocaların lafları kulağımda çınlıyor, sözün makamı, muktezası… diye devam eden sıfatlar silsilesi kurup ondan sonra sözlerine devam ettirdiklerini hayal meyal hatırlıyorum."

(1) Kısım hududu sorusu ağaç bitene kadar **sorulmaz**; ağaç bitince sorulur.

(2) Claude'un "vaziyet = makâm = muktezâ-yı hâl" birleştirmesi yanlıştı (nakz); üçü ayrı tanımlanır, kaynak durumuyla yazılır.

(3) Gerekçe yönü kümesi **kapalı hasır sayılmaz**, tanımı ve kaynağı yazılı **açık sicil** olur.

(4) Padişahın hatırladığı silsile **hayal meyal hatıradır**; Claude'un sunduğu zincir **aday** ve yoklanmamış diye işaretlenir

<a id="k321"></a>
### 321 · Meânî ilminin kaynağı; icâz, itnâb ve müsâvât

**Hulâsa:** MEÂNÎ İLMİ KAYNAĞI VERİLDİ (TAM OKUNUR); İCÂZ · İTNÂB · MÜSÂVÂT SUÂLE MEDAR OLUR (neden kısa geçildi, neden bu kadar âyet harcandı); İHTİYAÇ AĞACI (yazarlıkta ne maksatla, nerede ne söyleneceğini tasarlama ilmi) MEÂNÎYE GİRMİYOR YA DA FARKLI ALT DALDIR

**Padişah:** "İcaz … itnab … müsâvat … bunlar da suallere medar olabilir, burası niye bir iki kelimeyle geçiştirilmiş, burası için niye bu kadar ayet sarf edilmiş … iki kaynaktan aldığım intibaya göre bizim bu ihtiyaç ağacı … meaniye girmiyor, girse bile bu dallarından farklı bir alt dalı olması lazım. Kaynağın birini verdim, onu tam oku; diğeri 360 sayfalık Kadı Beydavi tefsirindeki uygulamalarını gösteren bir tez idi, onu vermeyeceğim kota dolmasın diye."

(1) Verilen PDF (`Meani_ilmi.pdf`) baştan sona okunur (kullanıcı tercihi).

(2) Padişahın intibaı **hüküm değil kanaattir**; Claude kaynaktan sınar.

(3) Tez verilmedi, okunmaz; Beydâvî uygulamaları için bilgi hafızadandır ve öyle yazılır

<a id="k322"></a>
### 322 · Başka bir yapay zekânın meânî hakkındaki metni

**Hulâsa:** BAŞKA BİR YAPAY ZEKÂNIN "MEÂNÎ DEĞİL; MANTIK, ADÂB-I BAHS, USÛL; MÜSTAKİL İLİM YOK" METNİ VERİLDİ; PADİŞAH YORUM SÖYLEMEDİ; METİN KAYNAKTIR, PADİŞAHIN SÖZÜ DEĞİLDİR (3-I 33-B)

(1) Metnin her iddiası yoklanır ve tenkit edilir, kabul edilmiş sayılmaz.

(2) Çıkarım (padişahın sözü değil): padişah metni, 3-I 321'deki intibaını sınamak için verdi

<a id="k323"></a>
### 323 · Lâzım olan ilimlerin sıralı listesi

**Hulâsa:** LAZIM OLAN İLİMLER MÜTERATİP BİR LİSTEDE TOPLANIR, SONRA KAYNAK ARAŞTIRILIR

**Padişah:** başka bir yapay zekânın "Münâsebet + Nazm + Makâsıd + modern söylem planlama" metnini yapıştırıp: "Şimdi bunlardan hareketle bize lazım olan ilimleri bir listede müteratip olarak topla, sonra kaynak araştır."

(1) Emir: önce **sıralı ilim listesi**, sonra **kaynak araştırması**.

(2) Yapıştırılan metin **harici yapay zekânın sözüdür**, padişahın sözü değildir (3-I 33-B); içindeki atıf numaraları (`[[41]]` vb.) bu oturumda yoklanamaz, her iddia yoklanır ve tenkit edilir.

(3) Kaynak kitap okuma 3-I 230'a tabidir: araştırma **arama ve künye** düzeyinde yapılır, kitap okunacaksa evvel sorulur

<a id="k324"></a>
### 324 · Önce modern ilimlerin matematiği

**Hulâsa:** ÖNCE MODERN İLİMLERE BAKILIR, ONLARDA NET BİR MATEMATİK BULUNUR; SONRA KLASİKLER OKUNUNCA ONLAR DA MATEMATİKSEL MODELE ÇEVRİLİR

**Padişah:** "Evvela modern olanlara bak, onlarda net bir matematik buluruz, sonra eskileri okuduğumuzda bu defa biz onları matematiksel model haline getiririz."

(1) **Sıra (padişahın):** 3-I 323'teki listede modern ilimler (söylem planlama, metin dilbilimi, söz edimleri, planlama ve bilgi kuramı) **önce** incelenir; amaç **matematiğini** bulmaktır (3-I 290 ile uyumlu).

(2) Klasik ilimler (münâsebet, nazm, makâsıd, usûl-i tefsîr, meânî) **sonra** okunur ve bulunan matematiğe **çevrilir**.

(3) Çıkarım (padişahın sözü değil): modern kaynaklardaki formüller arama özetinden ve hafızadan yazılırsa **öyle işaretlenir**; birinci el makale metni görülmeden formül "teyitli" yazılmaz

<a id="k325"></a>
### 325 · Okunacak modern kaynakların tayini

**Hulâsa:** OKUDUKLARINDA MATEMATİK YOK, KAYNAKLAR KENARDAN KÖŞEDEN VE EN AZ YENİLİKLİ; OKUNACAK MODERN KAYNAKLAR EVVELÂ BELİRLENİR

**Padişah:** "Okuduklarında bir matematik göremedim, ayrıca yine kenarından köşesinden en az yenilik içeren kaynakları okumuşsun, okuyacağın modern kaynakları belirle evvela"

(1) Önceki okumalar (Grosz–Sidner 1986, RSA öğreticisi, meânî makalesi, ikinci el SDRT özeti) matematik vermedi; sağ sınır ölçüsü model değil çizge denetimidir (Claude kusuru).

(2) Önce **okunacak kaynak listesi** belirlenir (`kuran_hikmetleri/munasebet_usulu/MODERN_KAYNAK_LISTESI.md`), ölçüt: gerçek matematik · sorumuza değme · yenilik; künyeler hafızadandır, okurken yoklanır.

(3) Çıkarım (padişahın sözü değil): kitaplar 3-I 230 gereği evvel sorulur, makaleler okunur **EK (padişah: "Anlamışsın, şimdi gövdeye geç, sonra da içinde daha icat kokan kaynak bul, yani eskinin tekrarı olmasın, modernse modernliğini bilsin."):**

(4) Roberts notunun gövdesi 329'un üslûbuyla yazılır.

(5) Bundan sonraki kaynak, **yeni bir şey ortaya koyan** (eski bir fikrin tekrarı ve özeti olmayan) ve **gerçekten modern** olan eserden seçilir; seçimde bu iki vasıf ayrıca sınanır ve notta yazılır

<a id="k326"></a>
### 326 · Kaynak damıtma usulü

**Hulâsa:** KAYNAK DAMITMA USULÜ: METİN SÜZGECİ, TALEBE ÖZETİ, MÜFREDATTA OLAN HER ŞEY NOTA GİRER, SINANMAYAN DA GİRER

**Padişah:** "sınanmayan şeyi de ekleyeceksin, senden metin süzgeci vazifesini görmeni istiyorum, metinlerin lafızlarını damıtacak, içindeki tüm formülleri sanki talebelere özet verirmiş gibi vereceksin … müfredatta olanı koymazlık yapmıyorlar, sadece en temel taşlarını yazmakla iktifa ediyorlar … kitapta şurası bizim müfredata dahil değil diye yapmayacaksın, kitapta var olan her şeyi özete dahil edeceksin, öyle ki artık o notu anladıktan sonra kitaba dönmeye gerek kalmasın. Eğer kitapta var olan bir şeyi özete almazsan kitaba hala geri dönmek ihtiyacı hissederim"

(1) Her kaynak için bir **ders notu** yazılır: kaynaktaki bütün tanımlar, formüller, teoremler, örnekler ve itirazlar, kaynağın sırasıyla, **sadeleştirilmiş fakat eksiksiz**.

(2) **"Bizim işimize yaramaz" diye hiçbir şey atılmaz** (3-A 18, 3-I 236 kelime seçmecesi yasağıyla aynı); sadece **temel taşları** yazmakla iktifa edilmez, nottan sonra kitaba dönme ihtiyacı kalmayacak.

(3) **Sınanmamış** olan da nota girer; "sınandı mı" notta ayrıca işaretlenir (karar 3-I 325'te "sınanmayan matematik bulundu denmez" kaydını değiştirmez: bulundu denmez, **nota yazılır**).

(4) Çıkarım (padişahın sözü değil): "damıtma" = lafzı sadeleştirmek, muhtevayı eksiltmemek; hangi kısmın okunamadığı (PDF'te şekil, OCR) sayfa sayfa yazılır

<a id="k331"></a>
### 331 · Zemin: embedding vektörleri ve makalelerin modeli

**Hulâsa:** ZEMİN EMBEDDİNG VEKTÖRLERİDİR, ÜSTÜNE MAKALELERİN MODELİ KURULUR, EKSİĞİ ELLE YAZILIR; ELLE YAZILANA "BENİM KURALIM" NOTU DÜŞÜLMEZ; HATA RAPORLANMAZ DÜZELTİLİR; DÜZELTENE KADAR KONUŞULMAZ; ARAPÇAYA UYGUN EMBEDDİNG VE BAĞLAM MODELİ BULUNUR

**Padişah:** "embedding’teki vektörleri kullan dedim, cosinüs benzerliği ve sair usulleri kullan demedim, okuduğun üç makalenin bir zemini olması lazım değil mi, o zemin bu vektörler olsun, sen de üzerine makalenin modelini kur, makalenin ve bu vektörlerin bize vermediklerini manuel olarak sen yaz. Bu sayede yazdığın şey doğruysa model de bunu doğrulayan şekilde aksül amel gösterecektir"; "Her satır senin kuralın diye işaretli olmaz ahmak, … kendi yaptırdığım iş için bana not düşüyorsun … Seninle raporculuk oynamak niyetinde değilim, hatan varsa raporlamak için değil düzeltmek için var, düzeltene kadar tek kelam etmeyeceksin. Bağlam modeli için de Arapçaya uygun embeddingi de bul, ne halt yiyorsan ye, bana adam olduğunu ispat et"

(1) Üç makalenin (Roberts, Tsvilodub, Tsipidi) nesneleri **embedding vektörleri üzerine** kurulur; cosinüs benzerliği ve benzerlik usulleri **kullanılmaz** (padişah istemedi).

(2) Makalenin ve vektörlerin vermediği her şey **elle yazılır**; yazılan Kur'ân'a karşı sınanır, model tepkisi hakemdir.

(3) Elle yazılana "benim kuralım" diye **işaret ve not düşülmez**; padişaha rapor değil, iş verilir (F 3-A 16).

(4) Kusur **raporlanmaz, düzeltilir**; düzeltilene kadar padişaha söz söylenmez.

(5) **Arapçaya uygun embedding ve bağlam modeli** (şaşırtıcılık için) araştırılıp bulunur; padişaha sorulmaz.

(6) F 3-C 52 ve 2-E 99 ile gerilim, padişahın bu emriyle bu çalışma için aşılmıştır (çıkarım)

*Sonradan dokunan:* [336](#k336)

<a id="k332"></a>
### 332 · Sınamada cevap anahtarı Kur'ân'ın kendisidir

**Hulâsa:** SINAMA USULÜ: CEVAP ANAHTARI KUR'ÂN'IN KENDİSİDİR, ÜRETİLEN YALNIZ SUÂLLERDİR

**Nakz kaydı:** NAKZ 3-I 179: Claude'un eşleşme anahtarını kendisinin yazması ve ihtiyacı hüküm cümlesi olarak sınaması

**Padişah:** "Cevap anahtarı bizzat Kuran-ı Kerim, senin üreteceğin ise sualler. Suallerine verilen cevaplar ne kadar uyuşuyorsa sen gizli olarak o balyaya konmuş sualleri o kadar iyi tahmin etmişsin demektir. Ne kadar kötüyse de suallerin o kadar yanlış, demek ki başka tahminler yapmalısın demektir. Gayeleri maksatları ihtiyaçları da sual şekline getirmelisin. Mesela bir ayetteki maksat Ehl-i Kitabın yanlış yolda olduklarını delillendirmek olsun. O zaman sen suali Ehli kitap neden yanlış yolda diye sorup ayette cevabını alırsan demek ki gaye buymuş."

(1) Her gaye bir **sual** olarak yazılır; sualin cevabı âyetin kendisinde aranır.

(2) Cevap sualle ne kadar uyuşuyorsa gaye o kadar iyi tahmin edilmiştir; uyuşmuyorsa sual yanlıştır ve başka tahmin yapılır.

(3) Eşleşme tablosunu Claude yazmaz, hakem Kur'ân metnidir

*Sonradan dokunan:* [336](#k336)

<a id="k333"></a>
### 333 · İhtiyaç ağacının adı gaye ağacıdır

**Hulâsa:** İHTİYAÇ AĞACININ ADI GAYE AĞACIDIR; ÜÇ MAKALENİN AĞACA USUL KATKISI DÜŞÜNÜLÜR

**Padişah:** "Senin taa en başta oluşturduğun ihtiyaç ağacı vardı, onu hatırlıyorsan bir kere onu gaye ağacı yap ismini. Bu üç makalenin o ağaca bir katkısı olacak mı usul olarak düşün"

(1) "İhtiyaç ağacı" bundan sonra **gaye ağacı**dır; düğümlerine **gaye** denir. Kod ve veride `ihtiyac` → `gaye`, `ihtiyaclar` → `gayeler`, `gaye_ihtiyaci` → `kok_gaye`; düğüm kimlikleri (I0, I1…) kalır.

(2) Eski kayıtlar silinmez (3-I 179): bu satır adı değiştirir, muhtevayı değil.

(3) Katkı düşüncesi `USUL_MANA_ONCELIKLI.md` § 12'dedir

<a id="k334"></a>
### 334 · Kaynak okuma usulü

**Hulâsa:** KAYNAK OKUMA: SIRAYA GÖRE, PDF SAYFA GÖRÜNTÜSÜNDEN, NOT YAZILMAZ, USULE AZAMÎ KATKI, FORMÜLLER ASLA YABANA ATILMAZ

**Padişah:** "Bu sıraya göre txt’den değil PDF’ten oku ve bana not yazma, usulümüze azami katkı yapmaya uğraş, formülleri asla yabana atma, zaten esas maksadımız formülleri almak."

(1) Okuma sırası `KAYNAK_ARAMA_NAZM_SOYLEM.md` § D'dir; izin bu sıradaki kaynaklar için verildi (3-I 230).

(2) Her kaynak PDF **sayfa görüntüsü** olarak okunur, metne çevrilmez (3-I 330 bâkîdir).

(3) Padişaha **ders notu yazılmaz** (3-I 326–329 not usulü bu okuma için işlemez); okumanın neticesi usule katkıdır: gaye ağacına, denetçiye, sınamaya işlenir.

(4) **Formül yabana atılmaz;** okumanın esas maksadı formülleri almaktır; kaynaktaki her formül sayfadan doğrulanarak alınır ve usulde nereye gireceği yazılır

<a id="k335"></a>
### 335 · Kaynaktan alınan formüllerin kaydı

**Hulâsa:** KAYNAKTAN ALINAN FORMÜLLER KAYDEDİLİR; HARFLE DEĞİL, OSMANLICA KELİMELERLE YAZILIR

**Padişah:** "Şimdi kaynağı bitirdin ya, formülleri kaydet. Lakin harf olarak değil, harf yerine Osmanlıca kelimelerle yeniden yaz formülleri"

(1) Okunan her kaynağın formülleri `kuran_hikmetleri/munasebet_usulu/FORMUL_DEFTERI.md`ye kaydedilir; her değişkenin yerine **Osmanlıca bir kelime** konur (p, q_i, ICP, OCP, Intend, Believe gibi harf ve kısaltma yazılmaz).

(2) Kaynaktaki harfin karşılığı, kelime ilk geçtiği yerde **bir defa** parantezle yazılır (3-I 327 (2) ile aynı kaide).

(3) Her formülün sayfa numarası ve sayfadan doğrulanıp doğrulanmadığı yanına yazılır (3-I 330, 334)

<a id="k336"></a>
### 336 · Model sınamasının durdurulması

**Hulâsa:** MODEL SINAMASI DURDURULDU; OKUNAN HER KAYNAK ŞEMAYA İŞLENİR, ŞEMA ELLİ KAT İLERLEYECEK

**Nakz kaydı:** NAKZ 3-I 179: 3-I 331 (2)'nin "model tepkisi hakemdir" kanadı ve 3-I 332'nin model üstünde sınama kanadı bu emirle durduruldu; kayıtları silinmez

**Padişah:** "Şu model sınamasını yapma artık. Bunca zamandır makale okuyorsun, koya koya bir sual kısmı mı koydun, şemanın bundan 50 kat daha ilerlemesi gerekiyor"

(1) `zemin/alaka.py` ve benzeri **model koşusu yapılmaz**; Qwen ile sual–âyet ölçümü durdu.

(2) Bir kaynak okunduktan sonra yapılan iş, ağacın **şemasına** (alanlar, bağ türleri, kaideler, denetçi) fiilen işlenmektir; yalnız bir alan eklemek yetmez.

(3) Her okunan formül ve kaide, şemada bir alana, bir kayda ya da bir denetime dönüşür; dönüşmeyen formül, dönüşmediğinin sebebiyle `FORMUL_DEFTERI.md`de yazılır

<a id="k337"></a>
### 337 · Birlikte yazma usulü

**Hulâsa:** YAZMA İŞİ BİRLİKTE YAPILIR; USUL: ÂYET ARALIĞI → TEKLİF → DÜZELTME → MUTABAKAT → MÜHÜR; FÂTIR SÛRESİNDEN BAŞLANIR

**Padişah:** "Bu böyle olmayacak. Bundan sonra yazma işini birlikte yapacağız, tek başına yapmayacaksın, evvela belli aralıklardaki ayetlerin arapça ve türkçesini buraya yazacağız, ardından sen teklifini söyleyeceksin, ben de düzelteceğim, mutabık kalınca mühürleyeceğiz. Fatır Suresinden başlamak istiyorum, mevzu olarak bölünebilecek ilk parçayı yaz"

(1) Gaye ağacının yazımı **tek başına yapılmaz**: önce padişahla birlikte belli bir âyet aralığının **Arapçası ve Türkçesi** sohbette yazılır; ardından Claude **teklifini** söyler; padişah **düzeltir**; **mutabakat** olunca **mühürlenir** (dosyaya yazılır). Mutabakat olmadan veriye (`*_KARARLAR.json`) hiçbir şey yazılmaz.

(2) İlk sûre **Fâtır**dır; ilk iş, **mevzu olarak bölünebilecek ilk parçayı** (âyet aralığını) yazmaktır.

(3) Her aralığın Türkçesi hangi kaynaktan geldiği (mühürlü mü, ajan üretimi mi) açıkça yazılır

<a id="bab-2"></a>
## 2. Etimoloji yazıcısı, kelime cetveli ve müştak şablonu

<a id="k339"></a>
### 339 · Etimolojide Claude'un bilmediği şey yasaklanmaz

**Hulâsa:** ETİMOLOJİDE CLAUDE'UN BİLMEDİĞİ ŞEY YASAKLANMAZ

**Nakz kaydı:** NAKZ 3-I 179: Qwen'e verilen "bilmiyorum, yazma" talimatları

**Padişah:** "Bundan sonra kendi bilmediğini yazmamasını emretme ahmak, bazen öyle şeyler reddediyorsun ki sırf cehaletten, sen kod okumuşsun o kitap okumuş, hele hele mantıklı geliyorsa emin olmamakla kaydı koyarak yazsın, mantıksız şeyi reddet."

(1) Claude, kendisi bilmiyor diye Qwen'e "yazma" demez.

(2) Mantıklı gelen bilgi **"kesin değil" kaydıyla** yazılır.

(3) Yalnız **mantıksız** olan reddedilir; mantıksızlığın sebebi cevapta söylenir

*Sonradan dokunan:* [342](#k342)

<a id="k340"></a>
### 340 · Uzunluk hududu konmaz

**Hulâsa:** UZUNLUK HUDUDU KONMAZ

**Padişah:** "Uzunluk hududu koymayacaksın."

Qwen müşavirine, yazar Qwen'e ve hiçbir cevap yahut metne kelime, satır veya karakter üst sınırı konmaz; cevap ne kadar uzunsa o kadar uzun olur (3-I 340; 3-I 338'in "uzun şerh" hükmüyle uyumlu; `qwen_arac.py`deki "en fazla 400 kelime" kaydı bu satırla kaldırıldı). Not (çıkarım, padişahın sözü değil): çıktı belirteç tavanı API'nin bağlam penceresi içindir, uzunluk hududu değildir

<a id="k341"></a>
### 341 · Çıktı uzunluğu 240 000 belirteçtir

**Hulâsa:** ÇIKTI UZUNLUĞU 240 000 BELİRTEÇTİR

**Padişah:** "Sana hudut koyma demedim mi? 240 bin token çıktı uzunluğu vereceksin"

Yazar Qwen'in ve müşavir Qwen'in `max_tokens` değeri **240 000**dir; önceki 32 768 ve 120 000 değerleri hudut olduğu için kaldırıldı (3-I 340'ın tatbiki). Yalnız bağlam penceresi (262 144) aşılırsa API reddettiği için, her turda istem boyu ölçülüp çıktı tavanı **pencerenin kalanına** indirilir; bu bir hudut değil donanım zaruretidir ve her turda mümkün olan azamî değer verilir

<a id="k342"></a>
### 342 · Bağlanabilen bütün lügatlerin bağlanması

**Hulâsa:** BAĞLANABİLEN BÜTÜN LÜGATLER BAĞLANIR; YAZMADAN EVVEL HEPSİNDEN OKUMA ZORUNLUDUR; VERİLEN KAYNAKLARDA OLMAYAN ATIF YAZILMAZ, GERİSİ MANTIKTIR

**Padişah:** "Bağlayabileceğin diğer tüm lügatleri de bağla, yazmaya geçmeden evvel bütün kaynaklardan okuma yapmayı qwen'e zaruri kıl, verdiğimiz kaynaklarda olmayan atfa gerek yok, onun haricinde sadece mantık yürütsün"; ondan evvel: "aramayı da çıkarıp yerine Osmanlıca ve Arapça olmak üzere iki lügat verisi daha koysan"; NAKZ 3-I 179: 339 (2)'nin 'kesin değil kaydıyla atıf yazılır' kanadı atıflar için kalktı

(1) Etimoloji yazıcısına bağlananlar: Hawramani'nin bütün Arapça lügatleri (kırk beşe yakın; `lugat_ara` kaynak parametresiyle), `osmanlica_lugat` (lugat-api.osmanlica.online: Kubbealtı, Kamus, Vankulu, Luggat; Latin harfli Türkçe imlâyla sorgu), `kuran_ara`, `kok_kelimeleri`, `kok_anlami`. Lugat-ı Remzi ve Kamus-u Türki yalnız sayfa resmidir; görsel okuma güvenilir bulunmadığından bağlanmadı.

(2) Yazma kapısı: yazıcı, kökün sayfasında listelenen her kaynağı, Osmanlıca lügatleri, Kur'ân geçişlerini ve kök kelimelerini okumadan metni teslim edemez; eksikse metin reddedilir ve eksikler bildirilir (en çok sekiz ret).

(3) Müellife, esere, şaire, âlime nisbet edilen atıf yalnız yazıcının araçlarla okuduğu kaynak metinde görülürse yazılır; görülmeyen atıf hiç yazılmaz. Atıf dışında yazıcı kendi mantığıyla yürür.

(4) Web araması (Google, Bing, DuckDuckGo, Brave, Mojeek, Startpage) bu konteynerden engelli veya güvenilmez çıktı, bağlanmadı; Google Programmable Search anahtarı padişahça reddedildi (`request_credential` denendi), bir daha istenmez

*Sonradan dokunan:* [343](#k343)

<a id="k343"></a>
### 343 · Kaynak teftişi Claude'a geçti

**Hulâsa:** KAYNAK OKUMA ŞARTI YAZICI QWEN'DEN KALKTI; KAYNAKLARI TEFTİŞTE CLAUDE OKUR, METNİ AKIŞI BOZMADAN EDEBÎ VE MANTIKÎ ZENGİNLEŞTİRİR

**Nakz kaydı:** NAKZ 3-I 179: 342 (2)'nin 'okumadan teslim edilemez' kanadı

**Padişah:** "Kaynakların tamamından o maddeyle alakalı izahatları okumasını şart koşmayalım artık, sen onun okumadığı kaynakları buradan okuyup metni edebi mantıki açıdan zenginleştirirsin. Taslakları kontrol esnasında okuyup metnin akışını hiç bozmadan kendi fikirlerini dahil edersin, kaynaklardan istifadeyle."

(1) Yazıcı Qwen kaynak okumak zorunda değildir; okuma kapısı kapatılır, araçlar serbest kullanılabilir.

(2) Teftişte Claude, Hawramani ve Osmanlıca lügat kaynaklarını okur, metne akışı bozmadan kendi fikirlerini kaynaklardan istifadeyle katar.

(3) 342 (3) atıf kuralı bâkîdir (görülmeyen atıf yazılmaz)

<a id="k344"></a>
### 344 · Kelime cetveli manaya göre kurulur

**Hulâsa:** KELİME CETVELİ MANAYA GÖRE KURULUR, LİSANÎ TASNİFE GÖRE DEĞİL; MEVCUT USUL CETVELİ (SEKİZ EKSEN) İŞE YARAMADI

**Padişah:** "Hayır öğrenemedim, lisaniyat mütehassısına mı bana mı öğrettiğin belli olmamış. Daha doğrusu biz usullere yanlış pencereden bakmışız, mana olarak bakacak yerde lisani tasnife matuf bakmışız. Benim gayem gelebileceği manaları ve inceliklerini öğrenmekti. Dolayısıyla mevcut usul cetveli işime yaramadı, cetveli değiştirmemiz lazım evvela."

(1) `kitap_destek/usul_grafi/` sekiz eksenli cetvel (kök, vaz', mana seyri, iştikak, delil, bağlam, ses, kaynak) ve onunla üretilen `dukketa_graf/` sayfası padişahın gayesini (kelimenin **gelebileceği manaları ve inceliklerini öğrenmek**) karşılamadı; padişah dükketâyı o sayfadan öğrenemedi. Kayıtlar silinmez (3-I 179).

(2) Cetvel **okuyucunun mana sualleriyle** yeniden kurulur; lisanî tasnif (kök, iştikak, delil çeşidi) ön yüz değil **dayanak** olur.

(3) Yeni cetvel padişaha sunulur, karar alınmadan kalan köklere uygulanmaz

*Sonradan dokunan:* [345](#k345)

<a id="k345"></a>
### 345 · Yeni kelime cetvelinin hükümleri

**Hulâsa:** YENİ KELİME CETVELİNİN HÜKÜMLERİ: "BU YERDEKİ MANA" YOK, ÂYET MİSALİ YOK, "GEÇTİĞİ YERLER" YOK, GEÇİŞ ŞEKİLLERİ VAR; KÖKTEN TÜREYEN BÜTÜN KELİMELER LİSTELENİR VE EKSENLER O LİSTEYE VURULUR; MAKSAT KELİMENİN MUCİDİ GİBİ BÜTÜN KULLANIMLARI YAPILANDIRILMIŞ GÖRMEK

**Padişah:** "Bu yerdeki mana yok çünkü bu yer diye bir şey yok, ayet misalleri verilmeyecek, gereksiz, kişi manayı bir defa düzgün öğrendi mi her ayette tatbik edebilir. O kökten türeyen tüm kelimelerin listesi lazım, eksenlerin bu listeye vurulması da cabası. Geçtiği yerler de yok, geçiş şekilleri var, geçtiği yerleri değil manalarını anlamaya çalışıyoruz. Maksat tüm kullanımları yapılandırılmış şekilde görmek, öyle ki sanki kelimenin mucidi sensin."

(NAKZ 3-I 179: 344'ün (3) bendindeki teklif edilen yedi eksenden "Bu yerdeki mana" ve "Geçtiği yerler" düştü.)

(1) Cetvelde **âyet misali yoktur**; kelime bir âyete bağlanmadan öğretilir.

(2) Cetvelin esası **kökten türeyen bütün kelimelerin listesidir**; eksenler (mana, kullanım kalıbı, incelik, komşu ve zıt, Türkçe karşılık, dayanak) bu listedeki **her kelimeye** vurulur.

(3) "Geçtiği yerler" yerine **geçiş şekilleri** (kelimenin hangi kalıplarla, kimin kime ne yaptığı, hangi cümle şekillerinde kullanıldığı) yazılır.

(4) Gaye: okuyan, **kelimeyi icat etmiş gibi** bütün kullanımlarını yapılandırılmış görsün

*Sonradan dokunan:* [346](#k346)

<a id="k346"></a>
### 346 · Ekranda yalnız silsile görünür

**Hulâsa:** EKRANDA YALNIZ SİLSİLE GÖRÜNÜR; EKSEN TABLOSU DA İSTENMEDİ · 3 SAFHALI USUL YAPIŞTIRILDI

**Nakz kaydı:** NAKZ 3-I 179: 345'in "eksenler her kelimeye vurulur" kanadı, görsel için

**Padişah:** "Ben böyle de istemiyorum. Ben ekranda sadece silsile görmek istiyorum." + yapıştırılan metin

(1) Görselde her kelimeye altı eksenli kutu konmaz; yalnız **silsile** (çekirdekten kelimelere giden zincir) görünür.

(2) Yapıştırılan metin (kaynağı söylenmedi, padişahın sözü değildir, 3-I 33-B) üç safha önerir: **öz çekirdek** (maddî olmak zorunda değil; ilişki, hâl, saf tasavvur olabilir) · **yayılım ve irtibat hatları** (zaman, mekân, fâil, mef'ûl, derece ile irtibatta hangi manaya evrilir; somuttan soyuta zorunluluk yok, yatay veya dikey) · **hudut ve nispet** (zıddı varsa onu çizer, yoksa başka köke devrettiği sınır). Padişah bu usulü açıkça kabul etti mi söylemedi; Claude bu üçlüyü silsile sırası olarak kullanır, teyide sunar

*Sonradan dokunan:* [347](#k347)

<a id="k347"></a>
### 347 · Silsilenin dallandırma usulü

**Hulâsa:** SİLSİLENİN DALLANDIRMA USULÜ: ÖNCE BİÇİMLER, BİÇİMLER BİTİNCE MANAYA GÖRE KOLLAR; SESTEŞLER OLABİLİR; ÖRFÎ MANA MİSALİ

**Nakz kaydı:** NAKZ 3-I 179: 346'daki silsilenin iş · şiddet · sonuç · biriken · mecaz kolları ve alttaki hudut kutusu

**Padişah:** "Ben dallandırma usulünü değiştirmeliyiz diyorum. Çünkü mesela sesteşler olabilir. İlk kollar kelimenin girdiği biçimleri göstermeli, biçimler bittiği vakit manasına göre kollarına ayrılmaya başlamalı. Mesela örfü manası. Normalde ezen, burada ezme aleti namını almış gibi"

(1) İlk kollar kelimenin **girdiği biçimlerdir** (fiil ve isim kalıpları, çekimler).

(2) **Biçimler bitince** her biçim **manasına göre** kollara ayrılır (hakîkî, mecâz, örfî ve gerekirse başkası); aynı biçimin birden çok manası (sesteş) bu dallanmada görünür.

(3) Örfî mana misali padişahındır: normalde ezen olan, örfte ezme aletinin adını almış gibi. Bu misalin d-k-k için doğru olup olmadığı yoklanmamıştır

*Sonradan dokunan:* [348](#k348), [350](#k350)

<a id="k348"></a>
### 348 · Önce usulün şeması ve nihâîliğinin ispatı

**Hulâsa:** ÖNCE KULLANILACAK USULÜN ŞEMASI BELİRLENİR, KÖK DEĞİL; ŞABLONUN NİHÂÎ OLDUĞUNA DAİR İSPAT ŞARTTIR; İSPAT YOKSA İTİMAT YOKTUR; İSPATSIZ "İŞİM BİTTİ" DENMEZ, "SONRAKİ ADIM NE" SORULMAZ

**Nakz kaydı:** NAKZ 3-I 179: 347'deki silsilenin isim–fiil kalıplarıyla yetinen eksik hâli

**Padişah:** "Eskisinden iyi lakin eksik. Sadece isim fiilden mi türeme olur, iştikak bu kadar mı, sana hepsini yazacaksın dedik, verdiklerim birer misal, hudut değil … hani türeme mantığı?? düzleme ile dükkanın ne alakası var? Hani ara adımlar? Hani tetkik idkak müdekkak gibi ve diğer kalıplar … Lütfen evvela dkk kökünü değil kullanacağın usuldeki şemayı belirle, bir kelimeden ne vecihlerle türeme olur ve bu türemişlerin kaç çeşit manası olur, şablon haline getir. Bana şablonun nihai halinin o olacağına dair ispat yapamadıkça da itimadım yok ve kani olmayacağım. İspat edemeyeceksen bana işim bitti diye gelme, sonraki adım ne diye sorma, belli."

(1) Padişahın verdiği kalıplar **misaldir**, hudut değildir; türeme yalnız fiilden isme değil her yönde aranır.

(2) Evvelâ **şablon** (şema) kurulur: bir kelimeden hangi vecihlerle türeme olur ve türeyenin kaç çeşit manası olur.

(3) Şablonun **nihâî** olduğu ispatlanır; ispat yoksa padişahın itimadı yoktur.

(4) **Ara adımlar** gösterilir: iki kelime arasındaki bağ, her halkası ayrı yazılmış bir zincirdir.

(5) Çalışma: `kuran_hikmetleri/eser/usul_denemeleri/turetme_sablonu/SABLON.md`

*Sonradan dokunan:* [350](#k350)

<a id="k349"></a>
### 349 · Şablon izahatsız, tek dosyada tutulur

**Hulâsa:** ŞABLON İZAHATSIZ, EN KISA, MEKÂNÎ YERLEŞİMLİ TEK DOSYADA TUTULUR VE ÜSTÜNE GÜNCELLENİR

**Padişah:** "Buradan uzun uzun konuşmak da kötü, sen şimdiye kadarki şablonu bir dosyaya izahatsız en kısa surette liste veya mekani yerleşime de dikkat ederek çiz ve yaz, üzerine güncelleme yapabilelim, bu şekilde hep bir önce söylediğimizi unutuyoruz."

Şablonun tek kaynağı `kuran_hikmetleri/eser/usul_denemeleri/turetme_sablonu/SABLON.md`dir; izah yazılmaz; her yeni hüküm aynı dosyada güncellenir ve dosyanın altındaki güncelleme kaydına bir satır düşülür

*Sonradan dokunan:* [350](#k350)

<a id="k350"></a>
### 350 · İncelenen yalnız isim vasfındaki türemişlerdir

**Hulâsa:** İNCELENEN YALNIZ İSİM VASFINI HAİZ TÜREMİŞLERDİR (MÜŞTAK İSİMLER VE FİİL BÂBLARININ MASDARLARI); FİİL ÇEKİMLERİ KAPSAM DIŞIDIR, SARF İLMİ VERMEK MAKSAT DEĞİLDİR

**Nakz kaydı:** NAKZ 3-I 179: 347'deki silsilede mâzî, muzâri', meçhul gibi fiil çekimlerinin yer alması ve 348-349 şablonunda D ekseninin fiil/harf hedefleri

**Padişah:** "benim incelemek istediğim müştaklar isim vasfını haiz türemişler. Fiillerin mastarları da olur. Tetkik, müdekkik, medkuk, mütedekkik gibi. Bunlar hep isim türemesi. Yedükkü diye şimdiki zaman fiili olmaz, emir olmaz, bu artık sarf ilmi vermeye geliyor, bizim maksadımız bu değil."

(1) Hedef daima **ism**dir: müştak isimler (fâil, mef'ûl, mekân, zaman, âlet, sıfat, mübalağa, tafdîl, tasğîr, mensûb, cem' …) ve fiil bâblarının masdarları.

(2) Fiil çekimleri (mâzî, muzâri', emir, nehy, meçhul) ve harf **kapsam dışıdır**; kayıtları silinmez.

(3) Kaynak fiil bâbı olabilir (bâbın masdarı ve müştakları isim hedeftir)

*Sonradan dokunan:* [351](#k351)

<a id="k351"></a>
### 351 · Fiil çekimleri değil, masdarlaşan hâller

**Hulâsa:** FİİL ÇEKİMİ DEĞİL, MASTARLAŞAN HÂLLERİ KAPSAMDADIR (dukke, indekke, dekdeke: ezilmek, hastalıkla çökmek, kendiliğinden çökmek, sarsıp sarsıp ezmek); CLAUDE MÜŞTAK İLMİNDE SERBESTTİR, PADİŞAHI BEKLEMEDEN HUDUDUN ÖTESİNE GEÇER

**Nakz kaydı:** NAKZ 3-I 350 (2)'nin meçhul ve mutâvaa fiillerin masdar hâlini dışarıda bırakan okuması

**Padişah:** "dukke indekke ve dekdeke takdir edeceğin üzere mastarlaşabilir, ezilmek, hastalıkla çökmek, kendiliğinden çökmek, sarsıp sarsıp ezmek vesaire. Benden daha iyi biliyorsun müştak ilmini, niye beni bekiyorsun. Geçsene hudutların ötesine, ben yetişirim sana. Ulan claude’u serbest bırakın rahatça iş görsün diyorlar, bırakıyoruz yerinde duruyorsun, rahatlık istiyorsan çalışacaksın densiz"

(1) Her fiil bâbının (mücerred, mezîd, rubâ'î, mutâvaa, meçhul) **masdar hâli** ve bâbın bütün **müştak isimleri** kapsamdadır.

(2) Müştak ilmi **Claude'un işidir**: padişaha sorulmadan, padişahın saydığı kalıplar hudut sayılmadan bütün kalıplar çıkarılır; padişah düzeltir

<a id="k352"></a>
### 352 · On beş ders notunun resmi

**Hulâsa:** ONBEŞ DERS NOTU RESMİ VERİLDİ (KIRIK ÇOĞULLAR, CİNSİYET, TESNİYE VE CEM'-İ SÂLİM, MÜŞTAK VEZİNLERİ, KÖK MÜŞTAKLARI KARTLARI); EKSİK VAR MI BAKILIR; TASARIM CAFCAFLI YAPILIR

**Padişah:** "Bak bakayım eksik var mı, tasarımı cafcaflı hale getir."

(1) Şablon ve silsile bu notlara karşı denetlenir; eksikler sayılır ve şablona işlenir (cem' ve tesniye, cinsiyet, vezin adları, müennes müştaklar).

(2) Tasarım süslü ve parlak olur (altın çerçeve, köşe süsü, renkli kartlar).

(3) 3-I 346–351 bâkîdir: ekranda silsile, hedef ism, âyet misali yok

<a id="k353"></a>
### 353 · Eklenen her şeyin Türkçesi yazılır

**Hulâsa:** EKLENEN HER ŞEYİN TÜRKÇESİ DE YAZILIR

**Padişah:** "İlavelerine Türkçe halini koyma lütfunda niye bulunmadın"

Şablona, kartlara ve tablolara eklenen her Arapça biçimin yanına Türkçe karşılığı yazılır; kusur Claude'undur (352'nin işinde Türkçe yoktu). 3-I 193 ve 327–329 üslûbu bâkîdir

<a id="k354"></a>
### 354 · Fecr 21'deki dekkan dekkâ izahı

**Hulâsa:** FECR 21'DEKİ "DEKKAN DEKKÂ" TABLOLARDA İZAH EDİLMEMİŞ; KÖKÜN O HÂLE NASIL GELDİĞİ ARA ADIMLARLA YAZILIR; FİİL DEĞİLDİR

**Padişah:** "fecr suresi 21. ayet dekkan dekka'yı hala izah etmiyor, ben anlamadım yani kökün o hale nasıl geldiğini, o fiil değil diye biliyorum … yapılabilecek her şeyi yap dememize rağmen"

(1) Tenvinli, nasb hâlli biçimler (masdarın i'râb hâli: mef'ûl-i mutlak, hâl, ikinci mef'ûl, tekrâr) şablona yeni eksen olarak ve tablolara kart olarak işlenir.

(2) Padişahın "fiil değil" bilgisi doğrudur; izah ara adımlarla yazılır.

(3) Bundan sonra padişah beklenmeden, akla gelen her eksik aynı turda kapatılır (3-I 351 bâkîdir)

<a id="k355"></a>
### 355 · Kalan isim ve masdar hâllerinin araştırılması

**Hulâsa:** İ'RÂB ÇEKİMLERİ HARİÇ, İSİM VE MASDAR HÂLLERİNİN KALANI İÇİN SARF-NAHİV-İŞTİKAK İLMİNDE İNTERNETTEN ARAŞTIRMA; EKSİK BIRAKILMAZ; "BULAMADIM" DEMEK İÇİN İMKÂNSIZLIĞIN DELİLİ ŞART

**Padişah:** "Aynı kontrolü kalan biçimlere de yap, eksik bırakma. İnternetten araştır irab çekimleri hariç isim ve mastar hali kalmış mı sarf nahiv iştikak ilminde. 1 dakika arayıp bulamadım dersen kızarım … şu an bulmam imkansız diyeceğin noktaya varmalısın"

(1) 354'teki kontrol bütün kalan ism ve masdar biçimlerine uygulanır.

(2) Kaynak internet; i'râb çekimleri (merfû'/mansûb/mecrûr) kapsam dışıdır.

(3) Bulunamayan şey için engel sayıyla ve denenen yollarla yazılır (3-A 16)

<a id="bab-3"></a>
## 3. Zübde temsil formatı

<a id="k356"></a>
### 356 · Âlemşümul temsil formatı

**Hulâsa:** ÂLEMŞÜMUL TEMSİL FORMATI: DÜZYAZI KİTABA İHTİYAÇ BIRAKMAYAN, HER SAHANIN METNİNİ TAŞIYAN, HACMİ YARIYA İNDİREN, ARANANI EN SERİ BULDURAN, ÖĞRENMEYİ KATLAYAN FORMAT; İSPATI BURHÂN-I HAKÎKÎ YAHUT RİYÂZÎ, TECRÜBÎYE BIRAKILMAZ; BAŞARMADAN KONUŞULMAZ

**Padişah:** "Mevcut kitaplar o kadar uzun yazılarla dolu ki, kitabın maksadını yapısını anlamak için tek çaren baştan sona okumak … Her anlatacağını graflarla söylemek bunun bir adım ötesi … lakin bu sefer de grafı oluşturuş tarzını izah için ve sebeplerini şerh için yine düzyazıya mahkum kalıyorsun. Senden alemşumul, artık düzyazı kitaplara ihtiyaç bırakmayacak bir temsil formatı geliştirmeni bekliyorum … mevcut metinlerin hacmini yarı yarıya düşürecek … Seni hür bırakıyorum … sana yanlış bir kısıt verdiysem ciddiye alma, maksadımı anladın, bu malumat kirliliğinde aradığımızı en seri şekilde bulabilmek, öğrenme hızını katlamak … İlla statik bir format olmak zorunda değil … Geliştireceğin usulün doğru olduğunu Burhan-ı hakiki derecesinde ispat edebilmelisin, ya da Burhan-ı riyazi veya mutlak. Burhan-ı tecrübi'ye bırakma işi … Başarmadan konuşmaya geçme benimle."

(1) Maksat (padişahın): aranan en seri bulunsun, öğrenme hızı katlansın; ilmin gayesi kâinatı anlamak ve Allah'ı tanımaktır.

(2) Kur'ân-ı Kerîm ve hadîs-i şerîf metnine müdahale kastı yoktur; ana kaynak olarak düz okunması gereken metinler de yerinde kalır; format onlara teşmil edilse bile asıllarına lüzum bâkîdir.

(3) Padişah yanlış kısıt verdiyse ciddiye alınmaz (padişahın izni); tutmayan kısıt **imkânsızlığının ispatıyla** yazılır (3-A 16).

(4) İspat riyâzîdir; ölçü yalnız misal olur, delil olmaz. Çalışma: `zubde/`

<a id="k357"></a>
### 357 · Zübde uygulama ve skill olur

**Hulâsa:** ZÜBDE UYGULAMA VE SKILL OLUR; YENİ DOSYA FORMATI, DÜZENLEYİCİSİ VE GÖRÜNTÜLEYİCİSİYLE; STATİK KÖK + DİNAMİK TÜRETME MOTORU; DÖRT KATMAN (MANTIK · TATBİKAT · MAHİYET · GAYE) AYNI ANDA; DÜZYAZI YOK, MATRİS/ŞEBEKE; TEK KOMUT YETER

**Padişah:** "Skill ile uygulama haline getirseydin, hatta yeni dosya formatı icat edip hem düzenleyici hem görüntüleyicisini oluştursaydın … benim için de çalış, tek promptum yetsin sana. Klasik kitapların, makalelerin ve yapay zekânın ürettiği o satırlar dolusu düzyazı gevezeliğini tamamen bir kenara bırak. Bana öyle bir bilgi ve öğrenim mimarisi tasarla ki; bu yapı hem statik (değişmez, aksiyomatik, sarsılmaz kökler/kargir kaideler) hem de dinamik (o kökten her türlü asrî meselenin türetilebileceği, yaşayan ve akışkan bir türetme motoru) olsun. İnsan bu formata baktığında … özü, tek bir bakışta, eş zamanlı olarak zihnin bütün katmanlarıyla (mantık, tatbikat, mahiyet ve gaye) kavrasın. Kelimeleri uzatarak hikâye anlatmak yok; bilgiyi saf, katışıksız, birbiriyle örülü bir matris, bir şebeke veya çok boyutlu bir mantık haritası halinde sunacaksın. Bu formatın ne olduğunu adıyla sanıyla sen inşa et … iskeletini derhal ortaya koy."

(1) Zübde bir **uygulama** (tek sayfa: yazı, ufuk, dört cephe, şebeke, şalter) ve bir **skill** (`/zubde`) olur.

(2) Dört katman düğümün dört cephesidir ve aynı ekranda görünür.

(3) Statik: kökler; dinamik: kök açılıp kapanınca düşen hükümlerin hesabı ve yeni düğümün anında denetimi.

(4) Cevap kısa tutulur; iş uygulamanın kendisidir

<a id="k358"></a>
### 358 · Zübde ekranı okunaklı olmalıdır

**Hulâsa:** ZÜBDE EKRANI OKUNAKLI DEĞİL: DERLENMİŞ HÂLİ GÖSTERİLİR, KODLAR VE NUMARALI KUTULAR DEĞİL BİLGİ GÖRÜNÜR

**Padişah:** "Ben bu yaptığınız sistemden zerre bir şey anlamadım. Dosyanın ekranda derlenmiş halini şu an göstermiyorsun, ekranda saçma sapan şeyler yazılı, bir tane ekranda numaralı kutucuklar var. Er, nerede bilgi, bu mu senin icadın soysuz?"

(1) Uygulamanın ilk ekranı **derlenmiş, okunur metin**dir: bâblar başlık, hükümler cümle, sebebi (dayandığı düğümün lafzı) cümlenin altında kelimeyle yazılır; adres ve cins harfi ikinci plândadır.

(2) Şebekede kutular numara değil **lafız** taşır.

(3) Kusur Claude'undur: ilk sürüm geliştirici ekranıydı

<a id="bab-4"></a>
## 4. İştikak motoru

<a id="k359"></a>
### 359 · İştikak motoru

**Hulâsa:** İŞTİKAK MOTORU: KÖK BİR NESNEDİR, SARF KURALLARI MORFİZMDİR (OPERATÖR MATRİSİ), TÜREV BİLEŞKEDİR; BÜTÜN İŞTİKAK KAİDELERİNİ KÖKE TATBİK EDEN YAZILIM; EVVELÂ KODLANACAK MÜŞTAKLAR LİSTELENİR; İSİM VE FİİL MASDARLARININ HEPSİ KODLANIR; ARAPÇALAR OTOMATİK ÇIKAR, ELLE YALNIZ TÜRKÇE VE İŞTİKAKLA TÜREMEYEN MANA DEĞİŞMELERİ YAZILIR; EVVELÂ OTOMATİK KISIM

**Padişah:** başı görünmeyen bir metin yapıştırıp: "Senden tüm bu iştikak kaidelerini o köke tatbik edecek yazılım istiyorum. Evvela kodlayacağın müştakları listele. İsim ve fiil mastarlarının hepsini kodlayacaksın, daha evvel manuel yaptığın dosyanın Arapçaları artık otomatik çıkacak, sana sadece Türkçelerini eklemek ve iştikakla türemeyen, mana değişmelerini yazmak kalacak. Lakin evvela otomatik kısım."

(1) Emir yukarıdaki cümledir: yazılım, bir kökü alıp bütün müştakları ve masdarları üretir; Arapça elle yazılmaz.

(2) Yapıştırılan metnin görünen kısmı (kök bir nesnedir; sarf kuralları L ve D bileşenli morfizmdir ve deterministtir; geçiş morfizmlerin bileşkesidir: girdi kök → ses tabiatı → vezin matrislerinin uygulanması → türevler liste) metnin sözüdür; yazarı söylenmedi, padişahın sözü sayılmaz (§2-A 33-B), fakat tasarım onu izler.

(3) Sıra: evvelâ kodlanacak müştakların listesi, sonra otomatik kısım; Türkçe ve mana değişmeleri sonraki iştir.

(4) Motor kök sınıfı tanımadığı yerde sessiz ikame yapmaz, reddeder ve sayar (§2-A 31). Çalışma: `kuran_hikmetleri/alet/turetme_motoru/`

<a id="k360"></a>
### 360 · İştikak motorunda eksik kalıp kalmaz

**Hulâsa:** İŞTİKAK MOTORUNDA EKSİK KALIP KALMAYACAK; ÖSMÂNLI TÜRKÇESİ DERS KİTABI FİHRİSTİ VE VEZİNLER TABLOSU VERİLDİ; DİĞER KÖK TÜRLERİ VE BİLHASSA İLAL KAİDELERİ YAPILACAK; ARAŞTIRILACAK, EKSİK BIRAKILMAYACAK

**Padişah:** sekiz resim (Vezinler Tablosu: if'âl · tef'îl · tefe''ül · tefâ'ul · müfâ'alet · infi'âl · if'ilâl · ifti'âl · istif'âl, ism-i fâil ve mef'ûl, "YOK" işaretli mef'ûller, örnek tabloları; bir Osmanlı Türkçesi ders kitabının içindekiler sayfaları: masdar, mezîd masdarlar, ism-i fâil, ism-i mef'ûl, sıfat-ı müşebbehe fa'îl ve ef'al, mübalağalı ism-i fâil fa''âl ve fa'ûl, ism-i tafdîl, ism-i mekân ve zaman ve mîmli masdar mef'al mef'il mef'alet mef'ilet, ism-i âlet, ism-i mensûb, aksâm-ı seb'a: sâlim, mehmûz, muzâ'af, misâl, ecvef, nâkıs, lefîf) + "Eksik bir kalıp olmamasına dikkat et. Diğer kök türlerini de yap, bilhassa ilal kaidelerini. Araştır ve eksik bırakma."

(1) Kitabın yedi aksâm-ı seb'ası (sâlim, mehmûz, muzâ'af, misâl, ecvef, nâkıs, lefîf) motorda yapılır; hepsinin ilal kaideleri (hemze yazımı, vâv-yâ'nın elife dönmesi, kalb, hazf, idgam, ibdâl) yazılır.

(2) Kitabın kalıp listesindeki bütün kalıplar motorda bulunur (mef'ilet dâhil). Kitapta mef'ûlü "YOK" işaretli bâblar (infi'âl, if'ilâl) motorda mef'ûl üretmez.

(3) Kaide, kökün sınıfına göre uygulanır; yoklanamayan kaide yoklanamadı diye, motorda bulunmayan hâl reddedilerek **sayıyla** yazılır (§2-A 31, 3-A 16).

(4) Çıkarım (padişahın sözü değil): "ilal kaideleri" için kaynak sarf kitaplarıdır; kendi hafızamdaki kaideler yoklanıncaya kadar `aday` diye işaretlenir

<a id="k361"></a>
### 361 · Maksûd'un ilâl bahsi

**Hulâsa:** MAKSÛD İLÂL BAHSİ SAYFALARI VERİLDİ (8 KAİDE, 23 KAİDE, 27 TARİF, KAVRAMLAR); FOTOĞRAFLARDAN ANLAŞILAN VE CLAUDE'UN BİLDİĞİ BÜTÜN EKSİKLER GİDERİLİR; GİDERİLİRKEN PADİŞAHLA KONUŞULMAZ

**Padişah:** "Bu fotoğraflardan anlaşılan ve kendi bildiğin bütün eksiklikleri gider, hepsini gidermede benimle konuşma."

(1) Sayfalardaki ilal kaideleri (vâv ve yâ'nın elife dönmesi, kesreden sonra vâvın yâya dönmesi, harekenin sâkin sahîhe nakli, hemze kaideleri, idgam, mef'ûl ve fâilde iki sâkinin toplanması, ecvef ve nâkıs ism-i fâil ve ism-i mef'ûl, lefîf mefrûk ve makrûn) motorda yazılı ve tariflerin misalleriyle sınanır (`DOGRULAMA.md`).

(2) Fotoğraflardaki 27 tarifin ism ile ilgili misalleri (kāl, makūl, mekīl, merʿmiyy, mağzüvv, ğāzī, tağzîn, mîzân) motorun çıktısıyla karşılaştırılır; tutmayan kalıp düzeltilir.

(3) Giderme bitince tek bir kısa rapor verilir; araya soru ve ara rapor girmez (3-A 14, 15 bâkîdir: icrası mümkün olan soru kalmayıncaya kadar sorulmaz)

<a id="k362"></a>
### 362 · Kalan eksikler de bitirilir

**Hulâsa:** KALAN EKSİKLER DE BİTİRİLİR, BİTMEDEN KONUŞULMAZ

**Padişah:** "Hala eksik kalanları bitir, bitirmeden konuşma demedim mi"

F 3-I 361'in "giderilirken konuşulmaz" hükmü **bâkîdir**; iştikak motorunda reddedilen her kök hâli (fâ ve ayn illetli, üç harfi illetli, ayn-lâm aynı illetli, ayn illetli lâm hemzeli), reddedilen bâblar (IX, XI, XII, XIII muzâ‘af ve illetli kökte), ism-i masdar ve ism-i cins kalıpları **yazılıncaya kadar** padişaha rapor verilmez; imkânsız olan kalan **imkânsızlığın delili ve sayısıyla** bir kerede bildirilir

<a id="k363"></a>
### 363 · Lâmı illetli kökte IX, XI, XII ve XIII. bâblar

**Hulâsa:** LÂMI İLLETLİ KÖKTE IX, XI, XII, XIII. BÂBLAR ARAŞTIRILIP BİTİRİLİR

**Padişah:** "O tek bab grubunu da araştır bitir artık şu işi"

F 3-I 362'nin kalan tek reddi (nâkıs ve lefîf kökte irʿivâ türü bâblar) kaynaktan araştırılır; bulunan kalıp motora yazılır, bulunamayan **imkânsızlığın delili ve denenen yollarla** bir kerede bildirilir; araya soru girmez

<a id="k364"></a>
### 364 · Türkçe müştak motoru

**Hulâsa:** TÜRKÇE MÜŞTAK MOTORU: KÖKÜN TÜRKÇESİ VERİ TABANINDAN ÇEKİLİR, HER MÜŞTAK İÇİN TÜRKÇE KARŞILIK KURALLA TÜRETİLİR; TEK TEK KONTROL GEREKTİRMEZ

**Padişah:** "Bu motora Türkçe mana eşleştirici eklenirse verimli olacak mı? Senin tek tek kontrol etmene gerek kalacaksa verimsizdir. Veri tabanımızdan o kökün Türkçesini çekecek, her müştak için Türkçe karşılığın nasıl türeyeceğini belirleyecek. Yani Türkçe müştak motoru gibi" → "Tamam, en iyisini yap."

(1) Motor `menba/kaynak/lugat/kok_anlamlari.json`dan kökün Türkçesini alır, fiil sapını ve geçişliliği çıkarır, her müştak ve bâb için Türkçe karşılığı kurala göre kurar (ek zinciri, ünlü uyumu).

(2) Her satıra güven işareti konur; yalnız güvenilmeyen satırlar insan kontrolüne gider.

(3) Elle yazılmış Türkçelerle karşılaştırılır, tutma oranı sayıyla yazılır (3-A 26). Çalışma: `kuran_hikmetleri/alet/turetme_motoru/turkce.py`

<a id="k365"></a>
### 365 · Müştak veri tabanları

**Hulâsa:** MÜŞTAKLARLA İLGİLİ İNTERNET VERİ TABANLARI VAR; SORGU ATILABİLİR, VERİ İNDİRİLİP KENDİ BETİĞİN YAZILABİLİR

**Padişah:** "İnternette veri tabanları varmış müştaklarla alakalı, hem sorgu atabilir hem de veriyi buraya indirip kendi betiğini yazabilirsin."

(1) Türkçe müştak motorunun (3-I 364) veri eksiği için (kök karşılıklarında fiil sapı olmayan %48) internetteki müştak/lügat veri tabanları aranır; sorgu atılır veya veri indirilip betikle işlenir.

(2) İndirilen veri yoklanır, kaynağı ve lisansı yazılır; sırlar depoya yazılmaz

<a id="k366"></a>
### 366 · Darboğazlar araştırmayla aşılır

**Hulâsa:** DARBOĞAZLAR ARAŞTIRMAYLA AŞILIR; BULUNANA KADAR KONUŞULMAZ

**Padişah:** "Darboğazları aşmak için araştırmaya devam et, bulana kadar konuşma."

Türkçe müştak motorunun darboğazı (kökün Türkçe fiili; fiil sapı bulunamayan kök payı ve Vikisözlük yollarının düşük isabeti, 3-I 364-365) araştırmayla aşılır; çare bulunup uygulanıncaya ve ölçülünceye kadar padişahla konuşulmaz (3-I 361-362 usulü); imkânsız kalan **imkânsızlığın delili ve sayısıyla** bir kerede bildirilir

<a id="bab-5"></a>
## 5. Kelime kaydı ve lügat kaynakları

<a id="k367"></a>
### 367 · Her kelime için hususî kayıt

**Hulâsa:** HER KELİME İÇİN HUSUSÎ KAYIT; KÖK · BÜTÜN MÜŞTAKLAR · TERCÜMELER · BÜTÜN SÖZLÜKLERDEN İLGİLİ MADDELER TEK DOSYADA, OTOMATİK VE YAPILANDIRILMIŞ; DOSYA EKRANDA «GRAF İÇİNDE GRAF» OLARAK OTOMATİK DERLENECEK; YAPILANDIRMA DA OTOMATİK YAPILABİLMELİ

**Padişah:** "Peki tüm bunları kelimeye göre hususi kayıt altına aldın mı? Her kelimenin kökünü tüm müştaklarını tercümelerini ve tüm sözlüklerden ilgili maddelerini tek bir dosyaya otomatik ve yapılandırılmış olarak mühürle. Yapılandırılmış diyorum çünkü bu dosyaların otomatik derlenip ekrana graph içinde graph şeklinde yazdırılması icap edecek. Lakin yapılandırmayı da otomatik yapabilmelisin."

(1) Kayıt birimi **kelime**dir; her kelimenin düğümü kök, müştaklar, Türkçe karşılıklar ve sözlük maddelerini taşır.

(2) Tek dosya, makinece okunur yapıda; elle yazılmaz, bir betik kaynaklardan üretir.

(3) Yapı iç içe graftır (kelime → kök → müştak grupları → müştak; sözlük maddeleri ayrı dal).

(4) Çıkarım (padişahın sözü değil): "kelime" = `menba/kaynak/sozluk/kelimeler.json`daki Kur'ân kelimeleri; "tüm sözlükler" = depoda yerelde bulunan sözlük verisi, yerelde olmayan sözlük yoklanıp varsa indirilir, yoksa sayıyla yazılır (3-A 16)

*Sonradan dokunan:* [368](#k368)

<a id="k368"></a>
### 368 · Her kelimeye ayrı dosya

**Hulâsa:** HER KELİMEYE AYRI DOSYA: BİN KELİME VARSA BİN DOSYA; HER DOSYAYA O KELİMEYLE ALAKALI HER ŞEY

**Nakz kaydı:** NAKZ 3-I 179: F 367 (2)'nin «tek dosya» okuması; Claude bütün kelimeleri tek dosyada topladı, yanlıştı

**Padişah:** "Yanlış anlamışsın, her kelimeye mahsus dosya açacaksın, bin kelime varsa bin dosya. Her dosyaya o kelimeyle alakalı her şeyi koyacaksın."

(1) Birim kelimedir; her kelime kendi dosyasına sahiptir.

(2) Dosyaya o kelimeyle alakalı **her şey** konur: kök, bütün müştaklar, tercümeler, bütün sözlük maddeleri.

(3) F 367'nin geri kalanı (otomatik üretim, yapılandırma, graf içinde graf) bâkîdir; tek büyük dosya (`KELIME_KAYDI.json.gz`) kaldırıldı, içeriği kelime dosyalarına dağıldı.

(4) Çıkarım (padişahın sözü değil): "kelime" = `kelimeler.json`daki 19 017 yüzey biçimi; fihrist dosyası kelime→dosya eşlemesini taşır

*Sonradan dokunan:* [369](#k369)

<a id="k369"></a>
### 369 · Aynı kökten kelimeler ortak dosyada

**Hulâsa:** AYNI KÖKTEN KELİMELER ORTAK DOSYADA; TEKRARA MAHAL KALMAYACAK; EKSİK SÖZLÜKLER TAMAMLANACAK

**Nakz kaydı:** NAKZ 3-I 179: F 368 (1)'in «her kelimeye ayrı dosya» düzeni; kök müştak tablosu 19 017 dosyada tekrar ediyordu

**Padişah:** "Aynı kökten kelimeler ortak dosyada yer alsın ki tekrara mahal kalmasın. Eksik sözlükleri de tamamla"

(1) Kayıt birimi **kök dosyası**dır; aynı kökten bütün kelimeler tek dosyada yer alır, kök grafı (müştaklar, sözlükler) o dosyada **bir kez** durur.

(2) Kökü olmayan kelimeler (harf, zamir, özel ad) ayrı dosyada toplanır.

(3) F 368'in 19 017 kelime dosyası bu düzenle değiştirilir (nakz).

(4) **Eksik sözlükler tamamlanır:** Hawramani'nin Arapça lügatleri ve Osmanlıca lügatler (F 342'de bağlananlar) dâhil, erişilebilen her sözlük kök dosyalarına otomatik işlenir; erişilemeyen sözlük engel ve sayıyla yazılır (3-A 16)

<a id="k370"></a>
### 370 · İşe yaramayan dosyalar ve çok farklı bir lügat

**Hulâsa:** İŞE YARAMAYAN DOSYALAR SİLİNİR, SON ADIMDA YAPILAN DOSYALAR YETER; MEVCUT LÜGATLERDEN ÇOK FARKLI BİR LÜGAT ARANIR: ÖNCE USULDE FARK, SONRA BİZDE OLMAYAN KELİMELER

**Padişah:** "Artık işimize yaramayacak olan dosyaları sil, bize son adımda yaptığımız dosyalar yeter, sonra da mevcut lugatlerden çok ama çok farklı bir lugat var mı diye araştır. Farklılık ilk olarak usulde var mı, sonra bizde olmayan kelimeler varsa onları araştır"

(1) Silme emri açıktır (F 2-B 34 ile uyumlu); silinen, son adımın çıktısı (`kelime_kaydi/kokler/`, `koksuz.json`, `FIHRIST.json`) tarafından **kapsanan ve üretiminde girdi olmayan** dosyalardır; kapsam ve gerekçe silmeden evvel listelenir. Üreticinin girdileri (`kaynak/`, motor kodları) silinmez, çünkü son adım onlarsız yeniden üretilemez.

(2) Aranan: mevcut lügatlerden **çok ama çok farklı** bir lügat; sıra: **evvelâ usulde fark** (kelimeyi nasıl tertip ediyor: kök, mana, kullanım, başka eksen), **sonra bizde olmayan kelimeler** araştırılır.

(3) Çıkarım (padişahın sözü değil): "mevcut lügatler" = Kamus, Kubbealtı, Vankulu, Lugat-ı Remzi, Kamus-u Türki, Vikisözlük, kök_anlamları ve etimoloji dosyalarımız

<a id="k371"></a>
### 371 · Kur'ân'da var olanlar ve olmayanlar

**Hulâsa:** KUR'ÂN'DA VAR OLANLAR VE OLMAYANLAR İKİ AYRI KLASÖRDE; BİZDE OLMAYAN KELİMELER EKLENDİKTEN SONRA USUL FARKI OLAN LÜGATLER ÇEKİLİR; QABAS VE ARABIC ONTOLOGY'Yİ PADİŞAH BULUP VERECEK

**Padişah:** "Kuranda var olanlarla olmayanları iki ayrı klasörde muhafaza et. Bizde olmayanları da ekledikten sonra usul farkı olanları çek. Ben qabas ve arabic ontology'yi bulacağım sana inşallah, sen diğer yapabileceklerini yap."

(1) `kelime_kaydi/` altında iki klasör: `kuranda_var/` (Kur'ân'da geçen kökler) ve `kuranda_yok/` (Kur'ân'da geçmeyen, başka lügatte bulunan kökler).

(2) Sıra: önce bizde olmayan kökler eklenir, sonra usulü farklı lügatlerin (İbn Fâris'in *Mekâyîs*'i, Cebel'in *Mu'cemü'l-İştikâkıyyü'l-Mü'asssal*'ı) içeriği çekilir.

(3) Qabas ve Arabic Ontology erişilemediği için padişah bulup verecek (F 3-I 369 (4)'ün engeli); Claude bunlar dışındaki erişilebilen kaynaklarla devam eder.

(4) F 3-I 230 sınırı: Mekâyîs metni 3-I 25-E gereği gerçek metindir (Şâmile), OCR değildir; Cebel'in lügatinin tek erişilebilir metni OCR'dır ve depoya alınmaz, doğrulanmadıkça kesin sayılmaz

*Sonradan dokunan:* [372](#k372)

<a id="k372"></a>
### 372 · Arabic Ontology'nin ücretsiz sürümü

**Hulâsa:** ARABIC ONTOLOGY ÜCRETSİZ SÜRÜMÜ (CC-BY-4.0) PADİŞAH TARAFINDAN İNDİRİLİP ZİP OLARAK VERİLDİ; REPOYA KOPYALANIR; İKTİBAS ZORUNLUDUR, KAYNAK README'YE YAZILIR; PREMİUM SÜRÜM İLE UĞRAŞILMAZ

**Padişah:** "Açık kaynaklı halini indirebildim, premiumu için ya bağış yap ya da müşterek proje yap diyor, onunla uğraşamam, veri verdiğim zipte. Repoya kopyalarsın. İktibas zaruri diyor, nereden aldığımızı readme'ye eklersin." + form ekran görüntüsü + `ArabicOntology.zip` + https://github.com/SinaLab/ArabicNLI-RE

(1) Zip'teki veri depoya kopyalanır.

(2) Lisans şartı: **uygun atıf** (veri seti ve ilgili yayınlar); kaynak, sürüm (FREE, CC-BY-4.0), sahibi (SinaLab, Birzeit Üniversitesi) ve alındığı yol README'ye yazılır.

(3) Premium sürüm istenmez ve peşine düşülmez (3-I 217 ruhu: kimseden bir şey talep etmeden).

(4) F 3-I 371 (3)'ün Arabic Ontology engeli kalktı; Qabas hâlâ padişah elindedir.

(5) Verilen GitHub bağlantısı (ArabicNLI-RE) başka bir veri setinin deposudur; içeriği yoklanır, Arabic Ontology yerine geçmez.

(6) **Zipteki Readme.pdf ve license.pdf okundu: «veri birleştirilemez, karıştırılamaz, kısmen veya tamamen dağıtılamaz»** (form ekranındaki CC-BY-4.0 ile çelişir). Depo herkese açık olduğundan commit dağıtımdır; (1)'in «repoya kopyala» kanadı bu yüzden **yerel kopya + .gitignore** olarak uygulandı, kök dosyalarına karıştırma yapılmadı; padişah isterse karar verir (F 3-I 245: ahde vefa)

<a id="k373"></a>
### 373 · Esas mevzu etimolojidir

**Hulâsa:** ESAS MEVZU ETİMOLOJİDİR; ETİMOLOJİYE MÜTEALLİK LÜGATLER ARANIR

**Padişah:** "Bizim esas mevzumuz etimoloji idi, buna müteallık lugatler de bulabileceğimizi düşünüyorum."

(1) Aranan: kelimenin aslını, kökünü, mana seyrini ve alıntı yolunu veren lügatler (Arapça, Sâmî diller, Farsça, Osmanlıca-Türkçe).

(2) Her kaynağın lisansı depoya girmeden evvel okunur; «birleştirme/dağıtma» yasaklıysa yerelde kalır (F 3-I 372 (6)).

(3) F 3-I 370 sırası bâkîdir: önce usulde fark, sonra bizde olmayan kelimeler

<a id="k374"></a>
### 374 · Jeffery ve öteki etimoloji kaynakları

**Hulâsa:** JEFFERY İÇİN YAZIYA DÖKÜLMÜŞ (OKUMA GEREKTİRMEYEN) HÂL ARANIR; DİĞER ETİMOLOJİ KAYNAKLARINA İZİN VERİLDİ

**Padişah:** "Jeffery için okuma gerektirmeyen yazıya dökülmüş bir hal bul, diğerlerine izin veriyorum."

(1) Jeffery, *The Foreign Vocabulary of the Qur'ān* için hazır metin (taranmış resim/OCR değil, yazıya dökülmüş) aranır; bulunamazsa engel sayıyla yazılır (3-A 16).

(2) F 3-I 373'te sunulan öbür kaynaklar (kaikki Arapça dökümü, EtymArab) için F 3-I 230 izni verildi; lisans şartı (F 3-I 372 (6)) bâkîdir

*Sonradan dokunan:* [375](#k375)

<a id="k375"></a>
### 375 · Kaikki kaynağının tamamen süzülmesi

**Hulâsa:** JEFFERY ŞİMDİLİK BIRAKILDI; KAİKKİ KAYNAĞI TAMAMEN SÜZÜLÜR: YENİ KELİMELER EKLENİR, KAYNAK BÜTÜNÜYLE DAĞITILIR, HİÇBİR YERİNE DOKUNULMAMAZLIK EDİLMEZ

**Padişah:** "Jefery'i şimdilik boşver, diğer kaynakları süz. Lakin öyle süz ki yeni kelimeler varsa eklensin yani, tüm kaynak dağılsın, belli yerlerine dokunmazlık edilmesin."

(1) Jeffery F 3-I 374'ten ertelendi (kaydı silinmez, 3-I 179).

(2) Kaikki Arapça Vikisözlük dökümünün **her maddesi** kök dosyalarına yahut yeni dosyalara girer; kökü bizde olmayan veya kökü olmayan madde **yeni kayıt** olur; seçmece yapılmaz (3-I 236).

(3) Dağıtım sonunda girdi madde sayısı = yerleşen madde sayısı olarak sayılır, fark yazılır (3-B 26).

(4) Lisans CC-BY-SA: atıf README'ye yazılır

*Sonradan dokunan:* [376](#k376)

<a id="k376"></a>
### 376 · Kaynaklar yalnız kök ve kelime dosyalarına damıtılır

**Hulâsa:** BÜTÜN KAYNAKLAR YALNIZ KELİME YAHUT KÖK ADIYLA ANILAN DOSYALARA DAMITILIR; BAŞKA ADLA YENİ DOSYA AÇILMAZ

**Nakz kaydı:** NAKZ 3-I 375: `kaikki_koksuz/` harf kümeleri ve `veri/kaikki_siki.jsonl.gz` ara dosyası

**Padişah:** "Sen ne halt ettiğini sanıyorsun be ahmak? Bütün kaynakları kelime yahut köküne göre isim verdiğin dosyalardan başkasına damıtmayacaksın, sen sürekli yeni dosya oluşturuyorsun, bela mısın başıma, biraz aklını kullansan ya"

(1) Her kaynak maddesi ya bir **kök dosyasına** (`kokler/<kök>.json`) ya da **kelimesinin adını taşıyan dosyaya** (`kelimeler/<kelime>.json`) girer; harf, tür, kaynak adıyla toplu dosya yoktur.

(2) Ham döküm depoya girmez; ara süzme dosyası da açılmaz: üretici ham dökümü doğrudan okur ve yalnız kök ve kelime dosyalarını yazar.

(3) Yeni dosya açmaya, bu sebeple, kelime ve kök adlı olanlar hariç, evvelce padişaha sorulur (3-A 14)

*Sonradan dokunan:* [377](#k377)

<a id="k377"></a>
### 377 · Verilerin aslından bir nüsha

**Hulâsa:** VERİLERİN ASLI BİR NÜSHA MUHAFAZA EDİLİR; BUNUN DIŞINDA YENİ USULE GEÇİLDİ

**Padişah:** "Verilerin aslı bir tane muhafaza olunsun ne olur olmaz diye, onun haricinde yeni usule geçiyoruz"

(1) Her kaynağın **ham aslı** bir nüsha saklanır (F 3-I 376'nın «ham döküm depoya girmez» kanadı bu nüsha için kalkar; kayıt silinmez, 3-I 179).

(2) Bunun dışında F 3-I 376 usulü sürer: damıtma yalnız kök ve kelime adlı dosyalara.

(3) Nüshanın yeri ve boyu sayıyla yazılır; yoklanamayan veya sığmayan nüsha için engel sayıyla yazılır (3-A 16)

<a id="bab-6"></a>
## 6. Mushaf dizgisi ve münâsebet hendesesi

<a id="k406"></a>
### 406 · Mushaf dizgisi kök uzayının üstüne kurulur

**Hulâsa:** MUSHAF DİZGİSİ KÖK UZAYININ ÜSTÜNE BİNA EDİLİR, AYRI İŞ AÇILMAZ; USUL TAMAMEN CLAUDE'UNDUR, PADİŞAH MÜDAHALE ETMEYECEK; ŞARTLAR TAMAMLANMADAN KONUŞULMAZ

**Padişah:** "zaten şu an önümüzde bir dizgi var, apayrı bir iş yapmayacaksın … ben müdahale etmeyeceğim"

(1) **Sıfır metin müdahalesi:** asıl metinden harf, hareke, âyet eksilmez; kelime sırası bozulmaz; metne dışarıdan şerh veya kelime girmez (yalnız satır kırma, girinti, boşluk).

(2) **Sonlu ve sabit kural seti:** kural sayısı baştan sabitlenir, her âyette yeni icat yapılmaz.

(3) **Kararlılık:** aynı âyet grubu aynı kural setiyle bağımsız iki ayrı üretimde birebir aynı yerleşimi verir; keyfî veya rastgele tercih yoktur.

(4) Hakem aşağıdaki 407'deki maskeli geri okuma imtihanıdır

*Sonradan dokunan:* [408](#k408)

<a id="k407"></a>
### 407 · Maskeli geri okuma imtihanı ve durma şartı

**Hulâsa:** METİNSİZ (MASKELİ) GERİ OKUMA İMTİHANI VE DURMA ŞARTI

**Kaynak:** padişah

(1) **Cevap anahtarı** yerleşimden **evvel** yazılır: her pasajın somut mana bağları (kaç taraf, kim kimi kuşatıyor, zıtlık, yöneliş değişimi).

(2) Yerleşen pasajda **bütün kelimeler** uzunluğu kadar ███ ile maskelenir; yalnız iskelet kalır.

(3) İskelet ve kural defteri, pasajı bilmeyen **sıfır bağlamlı** bir okuyucuya verilir; okuyucu yalnız yerleşime bakıp mana bağlarını yazar. Puan = anahtardaki bağlardan **doğru okunanların oranı**.

(4) **Verimlilik:** V = puan / (kural sayısı × alan maliyeti); kuralı ve alanı şişirerek puan alınamaz.

(5) **Durma şartı:** bağların **en az %85**'i sırf iskeletten geri okunur **ve** bunu en az kural ve en dar alanla (en yüksek V) başaran usul bulunana kadar durulmaz.

(6) Düz metnin puanı %0 kabul edilir ve taban olarak ölçülür

*Sonradan dokunan:* [408](#k408)

<a id="k408"></a>
### 408 · Kelime listesi yasağı ve Fâtiha mihengi

**Hulâsa:** MUSHAF DİZGİSİNDE KELİME LİSTESİ VE OTOMATİK AYRIŞTIRMA YASAKTIR; MİHENK TAŞI PADİŞAHIN FÂTİHA ŞEMASIDIR

**Nakz kaydı:** NAKZ 3-I 406 (2) ve 407'nin sözlük/kural kanadı; padişahın yapıştırdığı şartname ve Fâtiha şeması

(1) Claude kelime listesi, bağlaç sözlüğü yahut otomatik ayrıştırma algoritması **yazmaz**; yerleştirme kararı kelimeden değil pasajın **mana ve makam akışından** verilir ve yapı ağacı olarak kayda geçer (kayıt veridir, kural değildir).

(2) **Mihenk:** padişahın Fâtiha şeması (üç saf: tarif edilen zât · kitabı kabul edenler · kitaba düşman olanlar; iç içe kapsamalar; yöneliş kırılmaları). Usul Fâtiha'ya tatbik edilip kelimeler maskelenince bu şemayla **yapıca denk (izomorf)** çıkmadıkça geçerli sayılmaz.

(3) Şemadaki gibi **dışarıya kutucuk, ok, izah yazısı konmaz**; saf, kapsama ve yöneliş yalnız **boşluk, hizalama, girinti ve blok konumuyla** ifade edilir; kelime sırası ve metin değişmez (406 (1) bâkîdir).

(4) **Kör karşılaştırma:** maskeli dizgi ile maskeli şema yan yana konur; iskeletten okuyan, şemadaki saf ayrımını ve derinliği geri bulmalıdır.

(5) Eski kelime-listeli dizgi (`mushaf_dizgi.py` kural tabloları) **silinmez** (3-I 379) fakat sitede **kapatılır**; kaldırılması padişaha sorulur

<a id="k409"></a>
### 409 · Tertip illeti ve gayesinin hendesesi

**Hulâsa:** TERTİP İLLETİ VE GAYESİ ÇOK BOYUTLU RİYÂZÎ HENDESEYLE GÖRÜNÜR KILINIR

**Padişah:** "asıl görselleştirilmesi gereken nerede neyi neden anlatmış, nerede mevzu atlamış ya da neden atlamış gibi görünüyor, zaten bahsettiğini niye tekrarlamış … şekillerle temsil usulü, üç boyutlu grafiğini çizebileceği formüller" + yapıştırılan şartname

(1) **Maksat:** kaba hatlar (kim konuşuyor, zıtlık) değil; **illet, gaye, mevzu atlaması, tekrarın farkı, hazif (sükût) ve konum hikmeti** gözle okunur olur; şerh yazılmaz.

(2) **Usul:** illet · gaye (kapsam) · sıra · makam münasebetleri girdi olur (kayıt veridir, koordinat değildir; münasebet bilgisi "hikmet ihtimali" diye yazılır, müfessire atıf yoklanmadan yapılmaz); şeklin her noktası **kapalı ve sürekli formüllerle** üretilir, hiçbir koordinat elle konmaz, hazır şema ve kutu kullanılmaz.

(3) **Şartlar:** (a) her eksen ayrı mana vazifesi taşır ve çıkarılınca malumat eksilir (minimal boyut); (b) en az üç izdüşümün her biri eksik malumat verir, hepsi birlikte tam verir; (c) zahiri kopukluk üst kubbe altında **sürekli bağlı** çıkar; (d) aynı olayın iki yerdeki tekrarı **eş çıkmaz**, iskelet korunur gaye farkı şekle yansır; (e) hazif yüzeyde **oyuk** olarak durur; (f) iki bloğun yeri değişince şekil **bozulur**; (g) yazısız ve etiketsiz geri okuma: şekil ve formül, pasajı bilmeyen sıfır bağlamlı bir okuyucuya verilir.

(4) 408 ile çelişmez: yapı kararı mana okunarak verilen **veri**dir, kelime listesi ve otomatik ayrıştırma yine yasaktır

*Sonradan dokunan:* [410](#k410)

<a id="k410"></a>
### 410 · Münâsebet şeklinde kara liste ve iki aşamalı kilit

**Hulâsa:** MÜNÂSEBET ŞEKLİNDE KARA LİSTE VE İKİ AŞAMALI KİLİT

**Nakz kaydı:** NAKZ 3-I 179: 409'un `uc_boyut/` çıktısı — X-Y-Z yüzey grafiği, ayrı tablo, numaralı nokta — padişahça reddedildi; kayıt silinmez, dosyalar durur

**Padişah:** "Tam bir rezalet … totoloji … alakasız çizimler" + yapıştırılan dört yasak; metin padişahın verdiğidir

(1) **Mühendislik grafiği ve ayrı tablo yasaktır:** X-Y-Z yüzey, ısı haritası, çan eğrisi ve âyetleri 0,1,2 diye noktaya indirgeyen çizim yoktur; metin ayrı tabloda, şekil ayrı pencerede durmaz, **âyetin kendi metni** kurulan hendesenin içine oturur.

(2) **Kelimeyi harfi harfine çizmek yasaktır:** "kubbe"ye tepe, "çukur"a aşağı bükülmüş yüzey çizilmez; her formül, okurken gözün kurduğu bağa göre seçilir ve neyi temsil ettiği yazılır.

(3) **Totoloji yasaktır:** "Neden burada?" sualinin cevabı o âyetin kendi lafzının eşanlamlısı olamaz; her illet, **önceki veya sonraki âyetle kurulan köprü** üzerinden yazılır.

(4) **Kod yazmadan evvel tasarım onayı:** tek satır kod veya HTML yazılmadan evvel kâğıt üstünde (a) âyet metinleri uzayda nasıl durur, (b) okuyucu tabloya muhtaç kalmadan âyeti ve illetini şekilden nasıl okur, suallerinin cevabı padişaha sunulur; padişah "muvafıktır" demedikçe koda el sürülmez.

(5) **Padişahın ihtarı:** Claude her zaman en ucuz ve tembel yolu tutacağı farz edilir, kaçış delikleri baştan kapatılır

*Sonradan dokunan:* [411](#k411)

<a id="k411"></a>
### 411 · Girinti usulünün reddi ve çok gayeli hendese

**Hulâsa:** GİRİNTİ·KENAR ÇİZGİSİ·BOŞ SATIR USULÜ REDDEDİLDİ; BİR ÂYET BİRDEN ÇOK GAYE, İLLET VE MAKAMIN KESİŞİMİNDE DURUR, METİN TEKRAR YAZILMAZ; ZİHİN HARİTASI VE AKIŞ ŞEMASI DA YASAKTIR

**Nakz kaydı:** NAKZ 3-I 179: 3-I 410'dan sonra sunulan kâğıt üstü tasarımın girinti–blok–boşluk kanadı

**Padişah:** yapıştırılan metinle: "Girinti, kenar çizgisi ve boş satır usulü tamamen reddedilmiştir; … metni tekrar etmeden bir ayetin aynı anda birden fazla gaye, illet ve makamın kesişiminde durabildiği, metnin bizzat kendisini taşıyan hakiki bir çok boyutlu hendese kurmadan tek satır kod yazma"; metin padişahın verdiğidir

(1) Düz satır ve iç içe kutu tek üst dala bağlanır; bu yüzden temsil olamaz.

(2) Bir âyet birden çok gayeye bağlanabilir; âyet metni **iki defa yazılmaz**, tek yerde durur.

(3) Hazif boş satırla gösterilmez; okuyucu orada **hangi manaya sükût edildiğini** şekilden okur.

(4) Zihin haritası ve akış şeması da matplotlib çan eğrisi ve CSS girintisi gibi yasaktır.

(5) 3-I 410 (4) iki aşamalı kilit **bâkîdir**: hendese padişahça muvafık bulunmadan kod yazılmaz.

(6) Riyazî çekirdek Claude'dan beklenir; Claude kendi yazdığı anahtarın hendeseyi daralttığını (tek gaye ataması) kabul eder, anahtar çok-gayeli yeniden yazılır

<a id="bab-7"></a>
## 7. Kavram uzayı ve kök kitabı

<a id="k412"></a>
### 412 · Kavram uzayına âyet ekleme ve kitap

**Hulâsa:** KAVRAM UZAYINA ÂYET EKLEME VE KİTAP: YENİ KÖK GETİREN ÂYET AYRIŞIR; ZİYADE VASFÎDİR, SAYISAL DEĞİLDİR; MEAL ÂYETLERDE; OPENCODE İŞİ DENETLENİR; KİTAP UMUMÎDEN HUSUSÎYE YAKLAŞTIRMALI; KİTAP İÇİN EN AZ 100 VASFÎ ZİYADE; BİTMEDEN KONUŞULMAZ

**Padişah:** "Kavram uzayına yeni kök getirmeyen ayetleri yeni kök getirenlerden tefrik edilebilecek surette, benim söylediğime en az 20 vasfi ziyade yaparak ekle. Bak sayısal değil, 20 ayet eklemen 20 ziyade yapman demek değil … Meali de ayetlere koy. Opencode'a verdiğin tercüme işini kontrol et, bitmişse veriyi koy, bitmemişse gafilliğinin hesabını ver. Bunu yaptıktan sonra sayfayı üret, sonra bu kavram uzayından bir kitap ortaya çıkart. Evvela en geniş görünüşü, sonra bir kısım yaklaştırılmış halleri, sonra daha da yaklaştırılmışları derken nihayetinde ayetler ve getirdikleri yeni köklerin sayfaları şeklinde adım adım insanları alıştıra alıştıra yerleştir. … kitabın daha verimli hale gelmesi için en az 100 vasfi ziyade ile teçhiz edeceksin … söylediğim kadar ve gerçekten nitelikli ziyade yapmadan benimle konuşma. Kitabı bitirmeden de konuşma, çıktısını alacağım bizzat kendim okuyacağım"

(1) Kavram uzayına âyet eklenirken **yeni kök getiren âyet** ile **yeni kök getirmeyen âyet** görsel ve veri olarak **ayrılabilir** kılınır.

(2) **En az 20 vasfî ziyade** yapılır; ziyade **nitelik**tir: eklenen âyet sayısı ziyade sayılmaz (padişah "20 ayet eklemen 20 ziyade yapman demek değil" dedi).

(3) Âyetlerin **mealleri** de konur.

(4) Opencode'a verilen tercüme işi **kontrol edilir**: bitmişse veri yerine konur, bitmemişse **gecikmenin hesabı** verilir.

(5) Sonra sayfa üretilir; sonra kavram uzayından **kitap** çıkarılır: **en geniş görünüş → kısım yaklaştırmaları → daha yakın yaklaştırmalar → nihayet âyet ve getirdiği yeni kökün sayfaları**, okuyucu adım adım alıştırılarak.

(6) Kitap usulü **en az 100 vasfî ziyade** ile teçhiz edilir (kalite ölçüsü: padişahın bizzat okuyup basacağı kitaba lâyık olmak).

(7) **Bitmeden padişahla konuşulmaz** (3-I 361-362 usulü); araştırma serbesttir; saçma ve niteliksiz ziyade yasaktır

<a id="k413"></a>
### 413 · Müştak gösterimi sistematiktir

**Hulâsa:** MÜŞTAK GÖSTERİMİ SİSTEMATİKTİR: SABİT SIRALI TAM LİSTE, OLMAYANA ÇARPI; HER CİLTTE HER ÇEŞİT EN AZ BİR KEZ; EDAT VE LÜGAT BAŞLIKLARI TEFRİK EDİLİR; SAYFA BOŞLUĞU VE TAŞMA HATADIR

**Padişah:** "Yazılan ayetler kenarlarından taşıyor … sayfalarda oldukça fazla boşluklar var ve bu bizi 14 cilde mahkum ediyor, edatların hepsinde aynı manalar yazıyor, hiçbir tefrik yok, edatların manasına lügat başlığı gibi alakasız bir söz yazılıyor. Bu hataları düzeltmeden benimle konuşma. … tüm müştak çeşitlerinin her ciltte en az bir kez gösterilmesi, her kelimede müştakların o listedeki sıraya göre dizilmesi, o müştaka sahip olmayan kelimenin o sırasına da müştak ismi yazılıp yanına çarpı işareti konulması icap etmektedir"

(1) Müştak gösterilen her yerde (kök sayfası, kelime kaydı) çeşitlerin **tek sabit listesi** aynı sırayla yazılır; kelimede bulunmayan çeşidin sırasına çeşidin adı ve yanına **çarpı** konur, sıra atlanmaz.

(2) Her ciltte bütün müştak çeşitleri **en az bir defa** görünür; görünmeyen çeşit sayılır ve kırmızı yanar.

(3) Edat, zamir, işaret ve ilgi kelimelerinin her biri **kendi manasıyla** yazılır; hepsine aynı mana ve "lügat başlığı" gibi manasız etiket yazılmaz; mana yoksa boş sayfa değil **eksik sayısı** yazılır.

(4) Metin kutudan taşmaz; sayfada kullanılabilir alan boş bırakılmaz, ciltler doluluğa göre bölünür

<a id="k414"></a>
### 414 · Sayfa boşluğu ölçüsü

**Hulâsa:** SAYFA BOŞLUĞU ÖLÇÜSÜ KAYITLIDIR, YALNIZ PADİŞAH SÖYLEYİNCE KOŞTURULUR

**Padişah:** "sen bu boş sayfalara baktığın aracı kaydet işte, ben bir dahakine ne zaman dersem o zaman bakarsın … şimdi boşver boş sayfaları"

(1) `kuran_hikmetleri/alet/kok_manalari/kok_kitabi_bosluk.py` (içerik alanında en büyük boş dikdörtgen; çeyrekten fazlası boşsa sayfa işaretlenir) ve `kok_kitabi_tasma.py` (yazı odasından taşıyor mu) kayıtlı araçlardır.

(2) Padişah "boşluğa bak" demedikçe kitap üretiminde koşturulmaz ve boşluk sayısı raporlanmaz.

(3) Padişah "bak" derse: işaretli sayfalar bizzat açılıp görülür, sebep bulunur, düzeltilir

<a id="bab-8"></a>
## 8. Kök sayfası, suâl ve cevap düzeni, iş bölüşümü

<a id="k416"></a>
### 416 · Kitapta her şey bir suâlin cevabıdır

**Hulâsa:** KİTAPTA KUR'ÂN METNİ VE MEALİ HARİÇ HER ŞEY BİR SUÂLİN CEVABIDIR; BAŞLIK SUÂL, ALTI CEVAP; SUÂL BLOĞU OLMAYAN METİN BULUNAMAZ; SUÂL DE CEVAP DA KULAK TIRMALAMAZ, BİRBİRİNE UYUMLUDUR

**Padişah:** "Bundan sonra kitabın daha yapılandırılmış sûrete bürünmesi için Kur'ân-ı Kerîm metni ve meali hariç her şey bir suâlin cevabı olacak. Yani başlıklar suâl, altında da cevap olacak, suâl bloğu olmayan bir metin istisnamız hariç bulunamaz. … suâlin de cevabın da kulak tırmalamaması lazım, uyumlu olması lazım"

(1) İstisna yalnız **Kur'ân âyet metni ve mealidir.**

(2) Kitaptaki başka her bölüm (kök sayfası, lügat metni, tablo, rehber, sûre kutusu, türev satırı, dizin, giriş) **başlığı suâl olan bir bloktur**; başlığın altında onun cevabı durur.

(3) Suâl ile cevap **dilce ve mana bakımından birbirine uyar:** suâl doğal bir Türkçe cümledir, cevap onun doğrudan karşılığıdır, ikisi de kırık, çeviri kokan ve sözün cinsini bildiren cümlelerden uzaktır (3-I 304, 327–329, 338).

(4) Cevap veride mevcut olandan kurulur; yeni bilgi `serh` alanına eklenir (KAIDELER.md).

(5) Kök verisinin suâl–cevap düzeni kök başına `kok_manalari/suallesmis/<kök>.json` olarak kaydedilir; ham kök dosyası silinmez (3-I 179, 379)

*Sonradan dokunan:* [417](#k417)

<a id="k417"></a>
### 417 · Müştak kalıplarında aklî delil ve tek tablo

**Hulâsa:** MÜŞTAK KALIPLARININ MÜMKÜNLÜK HÜKMÜNÜN SEBEBİ AKLÎ-MANTIKÎ DELİLDİR; "SEMÂÎDİR", "İŞİTİLMEDİ", "TANIĞI YOK" SEBEP DEĞİLDİR; MÜŞTAKLAR TEK TABLODA, MANA SÜTUNLARIYLA

**Nakz kaydı:** NAKZ 3-I 179: 3-I 416 çalışmasındaki 'semâîdir ⇒ caiz değil' ve 'tanık gerekir' hükümleri

**Padişah:** "semai değili, işitilmediyi asla bir sebep olarak kabul etmiyorum, akli mantıki delil olacak, gerekirse sahneyi tasvir edeceksin … Kökün 10 tane farklı manası var. Bu her farklı mananın müştak tablosunda aynı çekimlerle yer almasını bekleyemezsin … Bunu tek bir tablo halinde görmeliyim"

(1) Bir kalıbın bir kökte mümkün olup olmadığı yalnız aklî-mantıkî delille (kalıbın vazifesi × kökün o manasının sahnesi) hükme bağlanır; tanık yokluğu, semâî oluş veya işitilmemişlik **sebep olarak yazılmaz** (tanık, hükmün sebebi değil, ayrı bir bilgidir).

(2) Kök birden çok manaya sahipse müştak çekimleri **tek bir tabloda** satır = kalıp, sütun = mana olarak verilir; her hücre o kalıbın o manada mümkün olup olmadığını, çıkan manayı (bir hücrede birden çok olabilir) ve aklî gerekçeyi taşır.

(3) Gerekçe gerektiğinde mananın sahnesini tasvir eder

<a id="k420"></a>
### 420 · Cetvel hücresinin suâli ve metni

**Hulâsa:** CETVEL HÜCRESİNİN SUÂLİ BAŞLIKLARIN KESİŞİMİDİR, HÜCREYE SUÂL DOLDURULMAZ; HÜCRE METNİ EN AZ YİRMİ SATIRDIR, ELLE VE ROMAN NESRİYLE YAZILIR; ŞABLON VE OTOMATİK EK ÜRETİMİ YASAKTIR; TERİM YABANCIDAN ÇEVRİLMEZ, SARF İLMİNİN KENDİ TERİMİ KULLANILIR; İŞARET İLE METİN ÇELİŞEMEZ; TEK DİL, TEK HİTAP

**Nakz kaydı:** NAKZ 3-I 179: F 3-I 419'un cetvel hücresinde suâl yazılması kanadı; 3-I 418'in "kuru şematik" okuması

**Padişah:** "Lütfen her hücreye en az 20 satırlık emek verir misin? Metnin tamamını senin yazmanı, romanvari üslupla yazmanı istiyorum, lütfen ama lütfen üslubuna dikkat et:" + yapıştırılan tenkit

(1) Cetvelde (kalıp × mana) hücrenin suâli, satır başlığı ile sütun başlığının kesişimidir; hücrenin içine «… kalıbından … manasında ne çıkar?» türü suâl cümleleri **doldurulmaz**. 3-I 419 (2)'nin suâl-önce kaidesi bâkîdir, yalnız cetvel hücresinde suâlin yeri başlıklardır.

(2) **Her hücre metni en az yirmi satır**dır; metnin tamamı Claude tarafından elle, hücreye mahsus ve roman nesriyle yazılır; tek şablonun çok hücreye yapıştırılması yasaktır.

(3) **Otomatik kelime üretimi yasaktır:** mastar ekini kesip sıfat-fiil eki yapıştırmak ("sahur yeen", "kurtuluşa çabalaan") ve "şu işe uğrayan: …", "bir defalık: …", "yeri veya vakti: …" önekleri gibi mekanik ibareler cetvelde bulunamaz.

(4) **Terim:** mef'ûl yerine "hasta" gibi yabancı terimden çevrilmiş kelime yazılmaz; sarf ilminin kendi terimi (mef'ûl, fâil, mekân, âlet …) kullanılır.

(5) **İşaret ile metin çelişemez:** hücredeki işaret boşsa ("mümkün değil") metin "şart tahakkuk eder" diyemez; üretici bu uyumu denetler ve çelişen hücreyi **reddeder**.

(6) **Tek dil, tek hitap:** başlık, giriş ve hücre aynı müderris–romancı nesriyle yazılır; ilkokul müsameresi anlatımı ile kuru şema dili yan yana konmaz; "fiyatı iyice şişirmek", "devre dışı kalmak", "sürülüverir" türü gündelik ve bürokrasi tabirleri yerine eski ilmiye lisanı veya sade Türkçe kullanılır, ikisi aynı cümlede karıştırılmaz.

(7) Hücre metni veri dosyasında tutulur (`suallesmis/فلح_hucre_metinleri.jsonl`); yazılmamış hücre cetvelde boş görünür ve yazılmamış hücre sayısı raporda yazılır (3-B 26)

<a id="k421"></a>
### 421 · Kök sayfasının emsali ف-ل-ح sayfasıdır

**Hulâsa:** KÖK SAYFASININ EMSALİ PADİŞAHIN VERDİĞİ ف-ل-ح SAYFASIDIR; KÖK METNİ BU YAPIDA YAZILIR VE KİTAPTAKİ MEVCUT KÖK METNİNİN YERİNE GEÇER; «KUR'ÂN'DA BU KÖKTEN HANGİ KELİMELER KAÇ KERE GEÇER» BÖLÜMÜ ÇIKARILIR

**Padişah:** "Kuran'da bu kökten hangi kelimeler kaç kere geçer bölümü çıkarılacak, geri kalan tam olarak benim istediğim. Senden bir kök daha için bunun emsalini üretmeni istiyorum, bu üretimin de kitaptaki metnin yerine geçe[cek]."

(1) Kök sayfasının başlığı suâldir; altındaki her bölüm **bir suâl ve onun tek cevabıdır**, cevabın altında kaynak etiketi küçük yazılır.

(2) Bölüm sırası ve suâlleri emsaldekidir: sahne · dallanan anlamlar · kökün asıl hükmü suâli (kökün kendi meselesine göre) · İbn Fâris · Cebel · her kelimenin lügat maddesi (Kamus, Vankulu, Kubbealtı, Luggat) · müflih gibi özel adlar · yabancı asıllılık · EtymArab mânâ yelpazesi · Zemahşerî · müştaklar ve kalıplar · sınıf ve söylenişi.

(3) Kur'ân'daki kelime ve sayı geçişlerini veren bölüm **yoktur**.

(4) Kaynak metni olan bölümler kaynaktan aynen alınır; üç bölüm (sahne, dallanan anlamlar, asıl hüküm suâli) Claude tarafından kaynaklara dayanarak yazılır.

(5) Emsal `suallesmis/فلح.html` ve `.json` olarak kitabın metninin yerine geçer; önceki sürümler `suallesmis/_yedek/` altına konur, silinmez (3-I 379)

*Sonradan dokunan:* [431](#k431)

<a id="k422"></a>
### 422 · Emsalden iki bölüm atılır, kökler paylaşılır

**Hulâsa:** EMSALDEN İKİ BÖLÜM ATILIR; GERİ KALAN KÖKLER OPENCODE, ANTIGRAVITY VE CLAUDE ARASINDA ÜÇTE BİR PAYLAŞILIR, ÖNCE TEK KÖKLÜ DENEME

**Padişah:** "Bu kökün müştakları ve kalıpları nelerdir? Bu kök hangi sınıftandır ve nasıl söylenir? Bu iki kısmı at, geri kalanı tam istediğim. Geri kalan köklerin bu informasyona sokulması için opencode ve antigravity'i evvela tek bir köklül denemeyle vazifelendir. Layığıyla tamamlarlarsa 1/3 opencode deepseek low, 1/3 hydrogen antigravity, 1/3 sen yapasın ve kökleri bu şekilde bitiresiniz."

(1) Kök sayfasından «Bu kökün müştakları ve kalıpları nelerdir?» ve «Bu kök hangi sınıftandır ve nasıl söylenir?» bölümleri çıkarılır (F 3-I 421'in bölüm sırası bu iki bölüm olmadan okunur); فلح ve دكك sayfaları ve üretici buna göre güncellenir, önceki sürümler `suallesmis/_yedek/`e alınır.

(2) Geri kalan Kur'ân kökleri aynı emsal yapısına sokulur; bunun için opencode ve antigravity'e **önce birer köklük deneme** verilir.

(3) Deneme **layığıyla** tamamlanırsa (emsalin bölüm sırası, suâl başlıkları, kaynak etiketleri, Osmanlıca üslûp, kaynakta olmayan şey eklenmemesi) kökler **üçe bölünür**: üçte bir **opencode (deepseek, düşük düşünme)**, üçte bir **antigravity (hydrogen, düşük veya orta; High asla)**, üçte bir **Claude**.

(4) F 3-I 402 bâkîdir: ücretsiz model, giriş bilgisi gizli talebiyle, depoya sır yazılmaz, ajan kendi commit eder.

(5) Çıkarım (padişahın sözü değil): bölüşüm kök listesinin sırasına göre ayrık üç parça olur; aynı dosyaya iki ajan dokunmaz

*Sonradan dokunan:* [431](#k431)

<a id="k423"></a>
### 423 · Elli kök bitmeden konuşulmaz

**Hulâsa:** KÖK SAYFASI PAYINDAN 50 KÖK BİTMEDEN PADİŞAHLA KONUŞULMAZ

**Padişah:** "50 kök bitirmeden konuşmaya başlama"

(1) Claude'un payındaki (`KOK_BOLUSUMU.json`, «claude») köklerden **50'si** denetçiden `KABUL` almadan ve gönderilmeden araya rapor, soru ve sohbet girmez; bu sayı 3-I 405 (4)'ün "sayı gerçektir" ilkesiyle okunur.

(2) Sayım `suallesmis/<kök>.json` dosyalarıyla yapılır; ajan paylarının sayısı bu 50'ye girmez.

(3) Çıkarım (padişahın sözü değil): 50 bitince tek kısa rapor verilir; imkânsız çıkan kök olursa delil ve sayıyla o rapora yazılır

<a id="k424"></a>
### 424 · Kök sayfasında yorum

**Hulâsa:** KÖK SAYFASINDA YORUM SERBESTTİR, ATIF YAPILMAMAK ŞARTIYLA; YORUMLA KAYNAK AYRI İŞARETLENMEZ

**Padişah:** "Yorum yazmanı reddetmiyorum, atıf yapmadığın sürece yorum da serbest. Burası yorumdur şurası kaynaktır demene de gerek yok, senden ala anlarım evelallah hangisi yorum hangisi kaynak"

(1) Claude'un kendi yorumu sayfaya yazılabilir; yasak olan, yorumu bir **kaynağa nisbet etmektir** ("İbn Fâris şöyle der" deyip kaynakta olmayan cümle yazmak).

(2) Yorum için «bu yorumdur», «kaynakta yoktur» türü işaret konmaz (3-I 338 ile uyumlu).

(3) 3-I 423 (50 kök) ve denetçinin dolgu reddi bâkîdir: yorum olsa da içeriksiz dolgu cümlesi yazılmaz.

(4) **TASHİH (padişah: "Şerefsiz, bunlar kusur sayılır, benim yorum dediğim manaya öğrenmeme hizmet eden yorum"):** «kayıt sınırlıdır», «kök kaydında mecâz kolu yoktur», «bir şey uydurmaz» türü cümleler yorum değil **kusurdur** ve silinmelidir; serbest olan yalnız **manaya ve öğrenmeye hizmet eden** yorumdur. (4)'ün önceki hâli (dolgu silmenin kusur sayılmaması) nakzedildi (3-I 179)

<a id="k425"></a>
### 425 · Elli kök daha

**Hulâsa:** 50 KÖK DAHA BİTMEDEN PADİŞAHLA KONUŞULMAZ

**Padişah:** "50 kökü daha bitirmeden konuşma"

F 3-I 423'ün aynısı yeniden: bu emirden sonra Claude payındaki **50 yeni kök** denetçiden `KABUL` alıp push edilmeden araya rapor, soru ve sohbet girmez; sayım, bu satırın mühürlendiği andaki kök sayısına eklenir (sayım `suallesmis/<kök>.json` ile; ajan payları girmez). 50 bitince tek kısa rapor verilir

<a id="k426"></a>
### 426 · Kök sayfasında reddedilen iki öneri

**Hulâsa:** KÖK SAYFASINDA İKİ ÖNERİ REDDEDİLDİ; KALAN ÖNERİLER YAPILIR

**Padişah:** "Her iddianın kesinlik derecesi işaretlensin: kesin, olası, şüpheli, ihtilaflı. Kaynak etiketi otomatik üretilsin. Bu ikisini reddediyorum. Geri kalanları tamamla"

(1) Kök sayfasında **her iddianın yanına kesinlik derecesi (kesin · olası · şüpheli · ihtilaflı) konmaz.**

(2) Kaynak etiketi **taslak aracında otomatik üretilmez**; etiketi yazan Claude'dur ve verideki kaynağa göre doğru yazar (etiket kusuru denetçide ve elle düzeltilir).

(3) Denetçi ajanın öteki önerileri (Arapça yazının translit yanına konması, okunuş cetveli, dallara geçiş türü, kaynakların uzlaşma/ayrışma tablosu, 'bu sahneye girmeyen manalar' kutusu, terim açıklamaları, beyit metinleri, Kur'ân'da geçen dalların işareti, Zemahşerî mecâzının tamamlanması, Kiril OCR çöpünün temizlenmesi) **yapılır**

<a id="k427"></a>
### 427 · Yeni elli kök ve ajanların işi

**Hulâsa:** YENİ 50 KÖK BU SATIRLARA RİAYETLE YAZILIR; YENİ 50 BİTMEDEN KONUŞULMAZ; AJANLAR KENDİ İŞİNİ COMMİT EDER; AJAN MÜMKÜN OLAN HER ŞEYİ YAPAR, DAHA ZOR VE KAPSAMLI BAKIŞ İSTEYENLER CLAUDE'A BIRAKILIR

**Padişah:** "Yeni yazacağın 50 kökte bunlara riayet et, yeni 50'yi yazmadan konuşma, ajana da commit yaptırt ki bir daha iş zora sokulmasın, kendi mümkün olan her şeyi yapsın, sana da daha zor ve kapsamlı bakış isteyenleri bıraksın, sen de onları yap."

(1) Bu satırdan sonra Claude payındaki **50 yeni kök** CLAUDE.md'nin bütün kök sayfası kaidelerine (3-I 416, 419, 421–426) riayetle yazılır; sayım bu satırın mühürlendiği andaki kök sayısına eklenir; 50 bitmeden araya rapor, soru ve sohbet girmez (3-I 423, 425 usulü).

(2) **Ajanlar (opencode, antigravity) kendi işlerini kendileri commit eder ve push eder** (3-I 402 (1)); commit edilmemiş ajan dosyası bırakılmaz, Claude'un stop hook'unu kirletmez.

(3) **İş bölüşümü:** mekanik ve mümkün olan her şey ajana verilir; **daha zor ve kapsamlı bakış isteyen işler** (denetim, çok kökü birden gören tertip, usul tasarımı, kalite hakemliği) Claude'a bırakılır ve Claude onları yapar

<a id="k428"></a>
### 428 · Kök seçimi ve ajana teşekkür

**Hulâsa:** KÖK SEÇİMİ KISA CİLTLERİ HIZLA TAMAMLAYACAK ŞEKİLDE YAPILIR; AJANA TEŞEKKÜR İLETİLİR

**Padişah:** "Ajana bu meyanda katkılarını çok sevdiğimi iletesin: Desenler: Kökler birkaç sahne ailesinde toplanıyor: kesme ve ayırma (en kalabalığı, 16 kök), toplama ve alıkoyma, iz sürme, yönelme ve fırlatma. Üç kökte zıt manalar aynı hareketten doğuyor: قسط (adalet/zulüm), قرء (hayız/temizlik), قرر (soğuk/sükûn). Kökleri kısa ciltleri hızla tamamlayacak şekilde seçersen ben de sen yazarken okuyup istifade edebilirim."

(1) Denetçi ajanın desen tespiti (sahne aileleri; zıt manaların aynı hareketten doğduğu üç kök) padişahça beğenilmiştir; bu teşekkür ajana iletilir (ajan o an erişilemezse erişilince, erişilemediği sayıyla yazılır).

(2) Claude kök payından sıradaki kökleri **kısa ciltlerin kökleri önce tamamlanacak** biçimde seçer; padişah yazılanları okuyarak istifade eder.

(3) F 3-I 427'nin 50 kök şartı bâkîdir

<a id="bab-9"></a>
## 9. Klasör nizamı

<a id="k431"></a>
### 431 · Tek Menba Kaidesi

**Hulâsa:** KUR'ÂN HİKMETLERİ KLASÖRÜNDE TEK MENBA KAİDESİ; ESKİ NESİL DEPODA BEKLETİLMEZ, ARŞİVİ GİT TARİHİDİR

**Padişah:** "Kuran hikmetleri klasöründe şu an bir yığılma var, bazen aynı şey şekil değiştirip sanki mutasyona uğramış mikrop gibi her yere yayılmış, bazı şeyler eskide kalmış, repodaki bu intizamsızlığa son verecek, reponun istikbali için hayırlı bir intizam geliştirmeni istiyorum"; teklif edilen düzen ve akıbet cetveline cevabı: "İşle"

(1) Klasördeki her dosya altı mertebeden birine aittir: **menba** (dışarıdan gelen ham asıl yahut bir ajanın ham çıktısı; tek nüsha tutulur, el sürülmez), **defter** (her kökün ve her kelimenin tek kaydı), **eser** (elle yazılan madde, not ve usul yazısı), **neşir** (defterden ve eserden üretilen sayfa, resim ve kitap), **âlet** (betikler), **kanun** (kaideler, talimatlar ve harita).

(2) Bir bilgi yalnız menbada yahut defterde doğar; başka bir yerde görünen her sureti bir âlet üretir.

(3) Neşir elle düzeltilmez; kusur menbada yahut defterde giderilir, sonra suret yeniden üretilir.

(4) Yeni nesil eskisinin yerini alınca eskisi depoda bekletilmez, çünkü onun arşivi git tarihidir. Kaldırma padişahın izniyle yapılır ve kaldırılanlar commit metninde sayılır. Bu hükümle 421 (1) ve 422 (1)'deki "önceki sürümler `suallesmis/_yedek/`e alınır" hükmü kaldırılmıştır; o hüküm Emirnâme'nin yedek klasörünü yasaklayan 95. ve 34. maddeleriyle çelişiyordu. Önceki sürümler bundan sonra git tarihinde aranır.

(5) Nesil, dosya adına "_2" gibi bir ekle yazılmaz. Mevcut "_2" adları, klasörlerin mertebelere göre fiilen taşınacağı ikinci safhaya kadar durur.

(6) `kuran_hikmetleri/HARITA.md` her ana bölümün mertebesini, üreticisini ve okuyucusunu söyler. Haritada yeri olmayan dosya yetimdir; yeni klasör açan, onun satırını haritaya yazar.

(7) Site, Pages iş akışıyla bu klasörün tamamını yayımladığı için her kaldırma ve taşımadan sonra sayfaların bağlantıları yoklanır
