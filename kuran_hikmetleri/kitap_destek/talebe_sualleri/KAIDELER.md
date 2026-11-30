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

## 3. Suâller
- **Her sayfa için 50 meraklı talebe suâli + 10 âlim suâli** (en az). Talebe: sıradan halktan, aç, meraklı, ilk defa okuyan. Âlim: çok kurnaz, karmaşık düşünme becerisine sahip ilim ehlinin aklına gelebilecek, ince ilişki ve itiraz suâlleri.
- Suâller **sayfayı satır satır okuyarak** doğar; sayfanın her parçasına (başlık, tablo, kutu, âyet, meal, türev satırı, lügat metni) dağılır.
- Talebe suâli: gördüğü şeyin neden öyle olduğunu, anlamadığı kelimeyi, çelişki gibi duran yeri sorar. Âlim suâli: Basra–Kûfe gibi görüş ayrılıkları, sarf–mana–belâgat–kelâm ilişkisi, kural dışı hâller, i'râb ve vakıf ihtimalleri, aynı kavramın başka yerdeki kullanımı, tasnifin tamlığı ve mukabil itirazlar.
- Suâlin kalıbı `ORNEKLER/` ve `MEVCUT/` içindeki PDF'lerdeki gibi kısa, kesin, tek konulu. Misaller örnektir, hudut değildir.
- **Suâller veritabanına yazılır** (§6). Yazılmayan suâl yok sayılır.
- **Kalite yetmezse daha fazla suâl istenir.** Ölçü: sayfadaki hiçbir parça suâlsiz ve hiçbir hata cevapsız kalmasın.
- **Mevcut suâller geçerlidir:** `MEVCUT/cilt_1_sayfa_01_10_sual_ve_duzeltme_kaydi.pdf` (sayfa 1–10 için 10 âlim + 10 talebe suâli) üstüne çalışılır, atılmaz.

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
  - Kök düzeyi: kök dosyasında `serh` listesi: `{"ayet": "2:7", "sual": "<no>", "metin": "…"}`.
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
