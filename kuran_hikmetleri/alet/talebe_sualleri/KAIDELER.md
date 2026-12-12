# Talebe suâlleri işinin kaideleri (yalnız bu işe mahsus)

Bu dosya padişahın bu iş için verdiği emirlerin tam hâlidir; ajanlar işe başlamadan evvel baştan sona okur. (CLAUDE.md'ye anlık iş kaidesi yazılmaz; bu yüzden ayrı dosyadır.)

## 1. Roller
| Rol | Kim | İş |
| :-- | :-- | :-- |
| Düzenleyici ve cevaplayıcı | **Antigravity, Gemini 4 Hydrogen (Medium)** | Sayfayı okur, öğrenmeyi baltalayan hataları düzeltir, suâlleri cevaplar, cevap için veriyi düzenler |
| Suâl üreticisi | Antigravity'nin **alt ajanı** | Sayfa için suâl yazar, veritabanına koyar |
| Hız ajanı | **opencode** (ücretsiz model, düşük düşünme) | **Aynı usulle**, ayrı cilt aralığında çalışır |
| Sayfa düzeni ve kod | Claude | Kitap üretici kodu, ansiklopedik ve bitişik sayfa düzeni, her 50 sayfada rastgele sayfa denetimi |

Ajanlar birbirine ve Claude'a müdahale etmez; herkes kendi işini yürütür.

## 2. Bir sayfanın işleme sırası (atlanmaz, sırası değişmez)
1. **Sayfayı kendin oku.** `python3 kuran_hikmetleri/kitap_destek/talebe_sualleri/sayfa_hazirla.py <cilt> <sayfa>` sayfanın resmini ve metnini `veritabani/cilt_<N>/_sayfa/` içine koyar; resme bak, metni oku.
2. **Öğrenmeyi baltalayan hataları bul ve düzelt:** yanlış kök karşılığı, boş veya kırpık karşılık, eşsesli (homonim) sızıntısı, edat ve zamir karışıklığı, yetim ayraç, yarım cümle, bitişik yazılmış meal, kopuk veya çakışık düzen. **Veri hatalarını kök dosyalarında düzelt.** Kod veya sayfa düzeni hatası varsa `veritabani/cilt_<N>/_kod_icin.md` dosyasına satır satır yaz (Claude giderir); kendin kodu bozma.
3. **Suâlleri aç:** alt ajan sayfa için suâl üretir (§3). Hata düzelmeden suâl açılmaz.
4. **Hepsini cevapla** (§4) ve cevabın kitabın kendisinde bulunması için veriyi düzenle.
5. Kalite yetmezse **daha fazla suâl iste** (§3 son madde); yetince sayfayı kapat.
6. `veritabani/ILERLEME.json` dosyasını güncelle (sayfa bitti, hangi ajan, saat).

## 3. Suâller: maksat, sınıflar ve süzgeçler

### 3.1 Maksat (suâl bu maksatlara hizmet etmiyorsa atılır)
Padişahın maksadı: (1) Kur'ân-ı Kerîm'i **manasıyla** öğrenmek; (2) köklerden manaların **türeme hikâyelerini** öğrenmek; (3) **az ezberle çok zihnî türetme** imkânına erişmek; (4) âyetlerin **münasebetlerini, gayesini, illetini, sebeb-i nüzûlünü ve hikmetlerini** öğrenmek; (5) yeni öğrenilen kökü **bir daha tekrarlamak zorunda kalmadan, imgelerle zihinde kalıcı** kılmak.
**Tek ölçü:** *Bu suâlin cevabını bir kez okuyan kişi, ezber yapmadan bir sonraki âyette veya başka bir kelimede kendi başına mana üretebilir mi?* Üretemiyorsa suâl atılır.

### 3.2 Cevabı kendinde mevcut suâl sorulmaz
Cevabı **zaten sayfada, o kökün kök kaydında veya kitabın başka bir yerinde basılı olan suâl sorulmaz.** Suâl, kitabın **henüz söylemediği** şeyi sorar (imge, türeme hikâyesi, kalıp anahtarı, münasebet, gaye, illet, sebeb-i nüzûl, hikmet, fark). Suâl yazmadan evvel sayfayı ve ilgili kök dosyalarını tara: cevap orada varsa suâl yazılmaz. Cevaplanan her suâl, kitabın o bilgiyi artık **kendisi** söylemesi için veriye eklenir (§5); böylece aynı suâl bir daha doğmaz.

### 3.3 Beş aslî suâl sınıfı (her sayfada bunlardan üretilir)
1. **Kök imgesi ve kalıcılaştırma:** Kökün doğduğu tek, somut, gözde canlanan sahne nedir; bu tek kare, kökün bütün türevlerini nasıl bir arada tutar? (Kuru Türkçe karşılığı ezberletmek değil, resmi mühürlemek.)
2. **Anlam türeme hikâyesi:** İlk bakışta ilgisiz, hatta zıt görünen anlamlar tek kökten hangi mantıkla dallanır? (Dalların bir hikâye olarak sırası.)
3. **Az ezberle çok türetme (çarpan):** Bir bâb, kalıp veya edatın anlamı nasıl büktüğü; bu bir kural öğrenilince başka hangi kelimeler sözlüksüz çözülür? (Tef'îl şeddesi, istif'âl eki, edat farkı gibi mekanizma anahtarları; tek kelime değil mekanizma sorulur.)
4. **Âyet münasebeti, gaye, illet, sebeb-i nüzûl:** Âyet neden tam burada, hangi akışın parçası, hangi itiraza veya hâle cevap, insanda ne inşa etmek istiyor? Önceki ve sonraki âyetle, sûrenin bütünüyle bağı.
5. **Hikmet ve kavram tercihi (furûk):** Yakın iki kelimeden biri neden seçilmiş; bu tercihin ahlâk ve hayat tasavvurundaki hikmeti nedir?

**Talebe ve âlim ayrımı ölçektedir:** *Talebe suâli* mikrodur (tek kökün imgesi, tek kelimenin hikâyesi, bir bâb veya edatın o âyetteki etkisi, âyetin hemen önündeki âyetle bağı; sade ve canlı). *Âlim suâli* makrodur (aynı kökün farklı sûrelerdeki kavramsal yolculuğu, iki yakın kavram arasındaki ince sınır, bir pasajın sûre bütünlüğü içindeki gaye–illet–sebeb-i nüzûl mimarisi, zihne yüksek türetme gücü veren derin kanunlar). Ayrım "ağır terim" ayrımı değildir.

### 3.4 Dört süzgeç (suâl bunlardan geçemezse listeye alınmaz)
1. **Matbaa ve dizgi yasağı:** Sayfa bölünmesi, boşluk, parantez, kök sayımı, tekrar basılan kelime, meal ibaresinin biçimi gibi **baskı ve yazılım** meseleleri suâl değildir; `veritabani/cilt_<N>/_kod_icin.md` hata günlüğüne yazılır (Claude giderir).
2. **Kuru i'râb yasağı:** Manaya, hikmete veya türetmeye doğrudan kapı açmayan saf i'râb ve ekol polemikleri (Basra–Kûfe şartları, istisnâ-i muttasıl/munkatı' ayrımı, mebnîlik hâlleri) elenir; i'râb ancak **mana değiştiriyorsa** (vakıf ihtimali mana doğuruyorsa) girer.
3. **İmge veya çarpan şartı:** Her kelime ve kök suâli ya kalıcı bir **görsel imge**, ya bir **türeme hikâyesi**, ya da başka kelimeleri çözdürecek bir **kalıp anahtarı** kazandırır. Tek kullanımlık sözlük kopyası ("şu kelime hangi kökten?") sorulmaz.
4. **Münasebet ve gaye şartı:** Her âyet suâli önceki–sonraki âyet bağına, gayeye, illete, sebeb-i nüzûle veya hikmete temas eder.

### 3.5 Üretim
- Sayı: suâl sayısı **süzgeçten geçen** suâller sayılır. Hedef sayfa başına en az 50 talebe + 10 âlim suâlidir; **hedefe ulaşmak için süzgeç gevşetilmez**, yetmezse sayfadaki kök ve âyetlerin komşu cepheleri (aynı kökün başka âyetlerdeki kullanımı, aynı mana ailesinin komşuları, aynı sûredeki bölüm gayesi) taranarak yeni suâl doğurulur.
- Suâller **sayfayı satır satır okuyarak** doğar; sayfanın her yeni kökü ve her âyeti en az bir sınıftan suâl alır.
- Suâlin kalıbı kısa, kesin, tek konulu. Sınıf adı `sinif` alanına (1–5) yazılır.
- **Suâller veritabanına yazılır** (§6). Yazılmayan suâl yok sayılır.
- Kalite yetmezse daha fazla suâl istenir; ölçü: süzgeçten geçen her fırsat suâl almış, her suâl cevaplanmış olsun.
- **Önceki suâller:** `MEVCUT/` ve daha evvel üretilmiş kayıtlar bu süzgeçlerden **yeniden geçirilir**; geçemeyen suâl silinmez, `veritabani/_eski_sualler/` altına taşınır.
- **Dayanak:** Kök imgesi ve türeme hikâyesi önce kök kaydındaki Mekâyîs, Cebel, Kamus, `esas_manalar` ve etimoloji metinlerine dayanır; veride hikâye yoksa akıl ve hâfızayla kurulur ve `kaynak_durumu` buna göre yazılır. Dayanaksız ve mantıkla savunulamayan imge yazılmaz.

## 4. Cevap kaideleri (en mühim)
- **"Veride yok", "bilmiyorum", "cevap veremiyorum", "veriye muhtaç" denmez; böyle bir durum veritabanında bulunmaz.** Her suâl cevaplanır.
- Cevap **akla ve mantığa yatkın**, münasebetleri ve karmaşık ilişkileri gösteren, **şerhe vâkıf kılan** olur. Padişah talebedir; ezbere hüküm değil, **muhakeme** ister.
- **Tefsir yapma salâhiyeti vardır:** aklını ve hâfızanı kullan. Hâfızadan nakledilen âlim, eser, hadis veya rakam kesin gibi yazılmaz; `kaynak_durumu` alanında `hâfıza` diye işaretlenir. Kaynağı görmediğin bir müellife söz isnat edilmez; isnadsız hikmet ve mantık serbesttir.
- Cevabın ihtiva ettiği bilgi **veride olmuyorsa veriye eklenir** (§5); böylece kitap o suâle kendisi cevap verir.
- Üslûp: **Ömer Seyfettin lisânı.** Sade, canlı, yerleşmiş Osmanlı Türkçesi kelimeleriyle (sual, cevap, mana, hâl, maksat, gaye, mukteza, münasebet, alâka, taksim, usul, ihtimal, kaide, mesele, mevzu…); kurulu, yerli yerinde, fasih ve veciz cümleler; sözün tesiri hedeflenir. Kırık, devrik, kelimesi kelimesine çeviri kokan, uydurma cümle yasaktır. Cevap **girizgâhla** açılır (ne denecek, niçin); umumî hüküm tekil ifadeyle ("bütün konuşma") değil "bütün konuşmalar / her konuşma" diye yazılır. Fiil, fail ve mefûl belli olur.
- Padişaha söylemediği şey isnat edilmez; sohbette sözün cinsini bildiren cümleler ("bu benim çıkarımım") kurulmaz.
- İslâm'ın emri ve nehyi istisnasız gözetilir; İslâm'a aykırı söz söylenmez.

## 5. Veri düzeltme kaideleri
- Hiçbir şey **silinmez**; taşınır, düzeltilir, yeniden tertip edilir. Silme gerekirse padişaha sorulur.
- Kök dosyaları (`kuran_hikmetleri/kelime_kaydi/kuranda_var/kokler/<kök>.json`) **düzelir**: yanlış anlam düzeltilir, boş alan doldurulur. `✅…✅` ve `❌…❌` işaretli sözlük metinlerinin **ham metnine dokunulmaz** (işaretler kalkınca ham metin birebir aynı kalmalı); bu alanlar düzeltilmez, düzeltme yeni alanlara yazılır.
- Yeni cevap bilgisi şu alanlara yazılır:
  - Kök düzeyi: kök dosyasında `serh` listesi: `{"tur": "imge|turetme|kalip|munasebet|gaye|illet|sebeb-i nuzul|hikmet|furuk", "ayet": "2:7", "sual": "<no>", "metin": "…"}`. Kitap bu alanları `tur`'a göre kök sayfasında ayrı kutularda basar.
  - Âyet düzeyi: `kuran_hikmetleri/kitap_destek/talebe_sualleri/serh/<sûre>_<âyet>.json` (aynı biçim).
- Kısa anlam ve edat düzeltmeleri hazır dosyalardadır: `kuran_hikmetleri/kitap_destek/kok_manalari/kisa_anlam_duzeltme.json` (`duzeltme` alanı) ve `edat_token_anlamlari.json`; yeni düzeltme buraya yazılır, kitap otomatik basar.
- Her düzeltme JSON olarak geçerli kalmalıdır; yazdıktan sonra `python3 -c "import json;json.load(open(dosya))"` ile denenir.
- Padişahın verdiği **düzeltilmiş nihai veri** (`MEVCUT/cilt_1_sayfa_01_10_nihai_duzeltilmis.pdf`) geçerlidir; Bölüm I tabloları, kök sınıfları (lefîf dâhil yedi), 18 kalıp ve mevzu kümeleri o hâliyle esastır.

## 6. Veritabanı (unutulmaz)
`kuran_hikmetleri/kitap_destek/talebe_sualleri/veritabani/cilt_<N>/sayfa_<NNNN>.json`
```json
{
  "cilt": 1, "sayfa": 11,
  "tespit_duzeltmeler": [{"hata": "…", "duzeltme": "…", "dosya": "…"}],
  "sualler": [
    {"no": 1, "tur": "talebe", "baslik": "…", "sual": "…",
     "cevap": "…", "cevap_turu": "veriden | tefsir | karma",
     "kaynak_durumu": "veri | hâfıza | akıl", "kaynak": "dosya veya ad",
     "veri_islemi": "cevap için veride ne yapıldı"}
  ],
  "kalite": {"talebe": 50, "alim": 10, "ilave_sual_istendi": false}
}
```
`veritabani/ILERLEME.json`: `{"cilt_N": {"son_biten_sayfa": N, "ajan": "antigravity|opencode", "saat": "…"}}`.

## 7. Uyanma ve devam
- Suâl veritabanına düştüğü anda düzenleyici onu görür: sayfa dosyasındaki `sualler` listesi cevapsız suâl taşıyorsa **önce onu bitirir**.
- Ajan durursa (kota dolduysa) `ILERLEME.json` eskir; bekçi betiği (`bekci.py`) ajanı "devam et" diye uyandırır. Kota dolması beklenen bir hâldir; işin bir haftada bitmesi beklenmez.

## 8. Commit
- **Her 50 sayfada bir** commit: `bash kuran_hikmetleri/kitap_destek/talebe_sualleri/commit_ve_it.sh "<ajan> cilt N sayfa A-B"`. Betik yalnız kök dosyalarını, `serh/` ve `veritabani/` yollarını ekler, `git pull --rebase` yapıp iter, çakışmada tekrar dener.
- Şifre, jeton ve giriş bilgisi hiçbir dosyaya yazılmaz.

## 9. Bölüşüm
- **Antigravity:** cilt 1, 11. sayfadan sonuna; sonra cilt 3…
- **opencode (ücretsiz model, düşük):** cilt 2, 1. sayfadan; sonra cilt 4…
- Sayfa numaraları `kok_manalari/apacik_kitap/cilt_N.pdf` dosyasındaki numaradır; Claude sayfa düzenini değiştirirse numaralar kayabilir, bu yüzden her sayfa dosyasında `pdf_sayfa_basligi` (sayfanın ilk satırı) yazılır.
