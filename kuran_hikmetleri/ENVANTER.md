# KUR'ÂN HİKMETLERİ KLASÖRÜ — TAM ENVANTER

**Soru:** `kuran_hikmetleri/` klasörünün içinde tam olarak ne vardır ve her biri nerededir?

**Hacim:** 98 357 dosya · 243 klasör · 3,1 GB (diskte; dosya boyutları toplamı 2,8 GB).
Bunun 71 007'si `kelime_kaydi/`de, 26 003'ü `kitap_destek/`te durur; yani dosyaların %99,1'i bu iki klasördedir. Geri kalan 21 klasör ve 31 kök dosya toplamı 1 347 dosyadır.

**Okuma payı:** Bu envanter dosya adlarından, uzantılarından, boyutlarından ve bazı belgelerin ilk satırlarından kurulmuştur. Klasörlerin işlevi adlarından ve bu oturumdaki çalışmalardan anlaşılanla yazılmıştır; her dosyanın içi okunmamıştır. İçi bilinmeyenler "adından" diye işaretlidir. Dosya dosya ham liste: `ENVANTER_HAM.txt` (klasör klasör, her klasörün uzantı sayımı, 45 dosyaya kadar olanlarda her dosya adı ve boyutu).

---

## I. KÖK DOSYALAR (31 dosya, doğrudan `kuran_hikmetleri/` içinde)

| Dosya | Boyut | Ne olduğu |
| :-- | :-- | :-- |
| `00_FIHRIST.md` | 126 KB | "Kur'an-ı Kerim Tertibindeki Hikmetler · Fihrist": sure ve kısımların kimlik düzeni (S001–S114, K001-01…), bütün çalışmanın haritası |
| `.gitignore` | 35 B | `kuran_hikmetleri_a3.pdf` ve `.hf_cache/` dışarıda tutulur |
| `derle.py` | 64 KB | Derleme betiği (kitap/sayfa üretimi) |
| `derleme_yapilandirma.json` | 1,8 KB | Derlemenin ayarları |
| `grafik_uretici.py` | 41 KB | Sure grafikleri üretici |
| `kategori_sayfa.py` · `kategori_sebep.py` · `kategori_yerlesim.py` | 5,6 · 11,6 · 48,6 KB | Kategori sayfası, kategori sebebi, kategori yerleşimi üreticileri |
| `kategori_yerlesim.html` | 4,7 MB | Kategori yerleşimi görseli |
| `kelime_mealli.py` | 1,9 KB | Kelime meâli üretici |
| `kok_agi.py` · `kok_agi.html` | 18 KB · 114 KB | Kök ağı üreticisi ve çıktısı |
| `kok_illiyet.html` | 958 KB | Kök illiyet (sebep) görseli |
| `kok_kategori.html` | 40 KB | Kök kategorisi görseli |
| `kok_sayfasi.py` | 21 KB | Kök sayfası üreticisi |
| `konu_ag.py` · `konu_haritasi.py` · `konu_vektor.py` | 6 · 10 · 4 KB | Konu ağı, konu haritası, konu vektörü |
| `konu_haritasi.html` | 827 KB | Konu haritası görseli |
| `kuran_hikmetleri.pdf` | 31,7 MB | Kitap PDF'i |
| `kuran_hikmetleri_kitap.html` | 5,7 MB | Kitabın tek sayfalık HTML'i |
| `kuran_hikmetleri_lugat.html` | 6,4 MB | Lügat HTML'i |
| `kuran_hikmetleri_elif_cuzu.html` | 2,6 KB | Elif cüzü sayfası |
| `mana_kategorisi.py` · `mevzu_kumeleri.py` | 5,6 · 7 KB | Mana kategorisi ve mevzu kümeleri |
| `nazm_blok.json` | 3,3 MB | Nazm blokları verisi |
| `nazm_uret.py` | 1 KB | Nazm üretici |
| `renk.js` · `renk_sozluk.json` · `sanal.js` · `sozluk_uret.py` | 19 KB · 392 KB · 2,2 KB · 3,1 KB | Renk ve sözlük betikleri; `renk_sozluk.json` aynı boyutta `kaynak/sozluk/` içinde de var |

## II. KÖK DÜZEYİNDEKİ 21 KLASÖR

| Klasör | Dosya | Boyut | İçeriği |
| :-- | --: | --: | :-- |
| `__pycache__/` | 2 | 83 KB | Python derleme artıkları (`kategori_yerlesim`, `mevzu_kumeleri`) |
| `a3_uret/` | 4 | 6,5 KB | A3 PDF üretim betikleri (`a3_birlestir.sh`, `a3_pdf_yaz.py`, `a3_render.js`, `.gitignore`) |
| `aws/` | 2 | 2,8 KB | AWS başlatma (`baslat.py`, `onyukleme.sh`) |
| `elif_cuzu/` | 6 | 681 KB | `elif_1.png` … `elif_6.png` |
| `etimoloji/` | 139 | 1,2 MB | Kök başına bir HTML etimoloji sayfası (`أبو.html` … `يوم.html`) |
| `grafikler/` | 10 | 2,1 MB | İki cetvel PNG'si (nüzûl, tertip) + `sureler/` altında 8 sure kesiti |
| `html_grafikler/` | 116 | 31,5 MB | `grafik_nuzul.html`, `grafik_tertip.html` + `sureler/` altında 114 sure detay HTML'i |
| `illiyet/` | 15 | 447 KB | İlliyet çalışması: 9 Python, 6 JSON (`cebir.json`, `metin_kenarlari.json`, ajan ve model betikleri) |
| `kaynak/` | 661 | 101 MB | Ham kaynaklar (aşağıda IV) |
| `kelime_kaydi/` | 71 007 | 305 MB | Kelime ve kök kayıtları (aşağıda III) |
| `kitap_destek/` | 26 003 | 2,3 GB | Kitaba destek her şey (aşağıda V) |
| `kok/` | 1 | 100 KB | Tek dosya: `صبر.html` |
| `lugat_verisi/` | 14 | 15 MB | 12 zip (etymarab tercümeleri, kubbealtı kök eşleştirmesi ×4, tamamlanacak kökler, yerleşemeyen maddeler vb.) + 2 örnek ("Ornek_01_Keft_Isaretli" md ve json) |
| `munasebet_usulu/` | 47 | 3,3 MB | Münâsebet usulü (aşağıda VI) |
| `nazm_elle/` | 114 | 27 MB | Sure başına bir nazm JSON'u (`001-fatiha.json` … `114-nas.json`) |
| `ornek/` | 8 | 760 KB | `nazm_35` örneği: 4 HTML + 4 PNG (düz, ezber, tefsir, v2) |
| `renk_elle/` | 45 | 2,4 MB | 45 sure için renk JSON'u (`001-fatiha` … `045-casiye`) |
| `sorular/` | 2 | 2,2 KB | `Q-2610-01-fatiha-gaye-pilotu.md`, `_SABLON.md` |
| `sureler/` | 118 | 148 KB | 114 sure klasörü (`001-fatiha` … `114-nas`), her birinde `sure.md`; 026, 027, 028'de ayrıca `gayeler-ve-hikmetler.md` (026'da ayrıca `mevzu_agaci.json`) |
| `veri_harici/` | 9 | 6,3 MB | Harici veri: `acikkuran/` (4 dosya: LICENCE, quranInfo.json, defaultAuthors.json, wordDetails.js), `eyupipler/` (4 dosya: quran-morphology.txt 6 MB, related-verses.json, surahs.json, word-translations-tr.json) |
| `zaruret_zinciri/` | 3 | 109 KB | `KAYNAK_ZINCIR.md` (96,6 KB), `DUZELTILMIS_ZINCIR.md`, `README.md` |

## III. `kelime_kaydi/` — 71 007 dosya, 305 MB

| Yer | Dosya | Boyut | İçeriği |
| :-- | --: | --: | :-- |
| `KOKLER.txt` | 1 | 80 KB | Kök listesi |
| `kuranda_var/FIHRIST.json`, `koksuz.json` | 2 | 2,6 MB | Kur'ân'da geçen kelimelerin fihristi ve köksüz kelimeler |
| `kuranda_var/kokler/` | 1 661 | 125 MB | Kur'ân'da geçen her kök için bir JSON (`ءبب.json` … `يوم.json`; en büyüğü `علم.json` 367 KB) |
| `kuranda_yok/FIHRIST.json`, `koksuz.json` | 2 | 29 MB | Kur'ân'da geçmeyen kelimeler: fihrist ve köksüzler |
| `kuranda_yok/kelimeler/` | 62 232 | 55 MB | Her kelime için bir JSON (`ERROR.json`, `NULL.json`, `adsiz.json`, `concept_334000148.json`, `become_happy.json` gibi bozuk veya Arapça olmayan adlar da var; Süryanî harfli adlar da) |
| `kuranda_yok/kokler/` | 7 016 | 86 MB | Kur'ân'da geçmeyen kök başına JSON (`ءءل.json` … `يود.json`) |
| `osmanlica/_hafiza.jsonl` | 1 | 5,5 MB | Osmanlıca çalışma hafızası |
| `osmanlica/kuranda_var/calisma/خلق/` | 90 | 420 KB | خلق kökünün Osmanlıca çalışması: `USUL.md`, `bolum_00_kok.md`, `bolum_01..N_kelime.md`, `bolum_72..76_mustak.md` (78 md) + `KAYNAKLAR/` (12: sözlük JSON'ları: arabic_ontology, cebel, etymarab, kaikki, mekayis, osmanlıca lügatler, renk, ses-mana, hakikat-mecaz, prototip tasnifleri) |
| `osmanlica/kuranda_var/duz_tercume_kaynagi/خلق.json` | 1 | 363 KB | خلق için düz tercüme kaynağı |
| `yanlis_kok_arsivi/_yerlesim_defteri.json` | 1 | 472 KB | Yanlış kök yerleşimleri arşivi |

## IV. `kaynak/` — 661 dosya, 101 MB

| Yer | Dosya | Boyut | İçeriği |
| :-- | --: | --: | :-- |
| `Concepts.csv`, `Relations.csv`, `KAYNAK_BILGI.txt`, `LICENSE_kurancilar_json` | 4 | 3,9 MB | Arabic Ontology tabloları; `kurancilar/json` deposundan (MIT) kopyalama bilgisi ve lisansı |
| `derveze/ICINDEKILER.md` | 1 | 24 KB | Derveze içindekiler |
| `feyzul_furkan/INDEKS_HAM.md` | 1 | 31 KB | Feyzü'l-Furkân indeksi (ham) |
| `lugat/` | 300 | 73 MB | `kok_anlamlari.json`, `mekayis_samela.txt` (6 MB), `mustak_osmanlica.jsonl` (19,8 MB), `osmanlica_sorgular.jsonl`; `arabic_ontology/` (README), `etimoloji/` (139 md + `_taslak/` 139 md), `ham/` (7 ham kaynak: Cebel, Muhassas, Esâsü'l-Belâga, Kaikki, Etymarab, Jeffery PDF, Kur'ân Arapça Korpusu), `pilot/` (صبر pilotu: html, json, kategori, lean, sema) |
| `mecalis/` | 120 | 74 KB | `KAYNAK_LISTE.md`, `gorsel/cilt1..5.md`, `sureler/001..114.md` |
| `ruku/ruku_baslangiclari.json` | 1 | 29 KB | Rükû başlangıçları |
| `sozluk/` | 5 | 5 MB | `SARF_NAHIV.md`, `kelimeler.json` (2,9 MB), `lemma_karsilik_uretim.json`, `renk_sozluk.json`, `yuzey_karsilik_bagi.json` |
| `sure/` | 114 | 8 MB | Sure sure JSON (`1.json` … `114.json`) |
| `sure_bolumlemeleri/sure_bolumlemeleri.md` | 1 | 114 KB | Sure bölümlemeleri |
| `tafseer/elmalili/` | 114 | 11 MB | Elmalılı tefsiri, sure başına bir md |

## V. `kitap_destek/` — 26 003 dosya, 2,3 GB

Doğrudan 3 dosya: `BAKARA_1-10_MUHUR.json`, `MUNASEBET_KANIT_OZETI.md`, `USUL_TEKLIFLERI.md`. 18 alt klasör:

| Klasör | Dosya | Boyut | İçeriği |
| :-- | --: | --: | :-- |
| `akis_semasi/` | 6 | 3,9 MB | Fâtiha akış şeması (mmd, html, png) |
| `dogrusal_diyagram/` | 5 | 365 KB | Doğrusal diyagram (py, png, svg, json) |
| `garip_usuller/` | 7 | 342 KB | Üç garip usul görseli (anlam asalları, metin devresi, kipu) + `ciz.py` |
| `gosterim_galerisi/` | 317 | 18 MB | Görsel galeri: 167 png, 139 svg, 7 py, 3 html, 1 md |
| `kafes_ornek/` | 22 | 1,4 MB | Kafes örnekleri (1, 2, 3 sürümü) |
| `kanun_genelleme/` | 9 | 1,6 MB | Kanun genelleme (py, json, png, html) |
| `kaynak_metin/` | 5 | 1,7 MB | Şâmile'den münâsebet kitapları: Nazmü'd-Dürer, el-Burhân, Tenâsüku'd-Dürer, Merâsıdü'l-Metâli' + README |
| `kok_manalari/` | 25 284 | 2,2 GB | En büyük klasör (aşağıda ayrıca) |
| `kompakt_usul/` | 6 | 360 KB | Kompakt usul (USUL.md, faktör, önce/sonra görseli) |
| `lugat_ajan/` | 60 | 654 KB | Lügat ajanı betikleri ve talimatları (5 py, 4 md, 1 txt), `kirp/` (35 json), `tercume/` (11 json), `__pycache__/` |
| `mana_formulu/` | 5 | 404 KB | Mana formülü (USUL.md, formul.py, mana imzası png/svg) |
| `ontoloji_eslestirme/` | 23 | 2,4 MB | `TALIMAT.md`, `uygula.py`, `girdi/` (10 json), `cikti/` (10 json) |
| `talebe_sualleri/` | 145 | 16 MB | Talebe suâlleri işi: 10 doğrudan dosya (KAIDELER, GOREV, SUAL_MAHIYETI, AJAN_ISTEMI, betikler), `MEVCUT/` (2 pdf), `ORNEKLER/` (2 pdf), `derleme/` (6), `serh/` (58 json), `veritabani/` (67: `cilt_1`, `cilt_2`, `_eski_sualler`) |
| `turetme_motoru/` | 79 | 5,8 MB | Türeme motoru: 43 Python betiği, 4 sh, `DOGRULAMA.md`, `MUSTAK_LISTESI.md`, `veri/` (6: ar_kok.jsonl 3,6 MB, Vikisözlük, WordNet), `__pycache__/` (24) |
| `turetme_sablonu/SABLON.md` | 1 | 6 KB | Türeme şablonu |
| `usul_defteri/` | 8 | 154 KB | `USUL_DEFTERI.md` (39 KB), `ARAMA_KAYDI.md`, `KAMIL_ISPAT_DURUMU.md`, json ve tara/tekrar betikleri |
| `usul_ornekleri/` | 11 | 1,1 MB | Beş usul örneği (biofabric, kovan, anlamsal zemin, iç içe çizgi, tablolu Euler) png+svg |
| `veled_graf/` | 7 | 250 KB | Veled grafı (agac.json, veled_graf.pdf, usulun_usulu.pdf, dot, betikler) |

### `kitap_destek/kok_manalari/` içi (25 284 dosya)

**Doğrudan 68 dosya:** `ANLIK_KAIDELER_ARSIVI.md`, `KOK_KAIDELERI.md` (85 KB), `KOK_ESAS_MANALARI.json` (1,6 MB) ve `.md` (170 KB), `KAVRAM_UZAYI.json` (830 KB), `KOK_BOLUSUMU.json`, `KOK_UZAYI_ZIYADELER.md`, `KATEGORI_AGACI.md`, `KAPAK.json`, `KAPAK2.json`, `SAYFA.json`, `SAYFA2.json`, `kisa_anlam_duzeltme.json`, `lugat_ebat.json`, `edat_token_anlamlari.json`, `olay_orgusu_teklif.json`, `turev_sinif_duzeltme.json`, `yerlesim_onbellek.json` (4 MB); görseller `kavram_uzayi.html` (2,6 MB), `kavram_uzayi.png`, `kavram_uzayi_yakin.png`, `kok_uzayi.html` (7 MB), `kok_uzayi_uzak.png`, `kok_uzayi_yakin.png`, `zihin_haritasi.html`; şablonlar `kavram_uzayi_sablon.html`, `kok_uzayi_sablon.html`; 37 Python betiği (kök kitabı, kök sayfası, lügat sayfa/kapak/atlas, mushaf dizgisi, morfo, mecâz yaması, qwen_kok, topla, yerleşim …); 3 JS (`mustak_cizim.js`, `ziyade_sina.js`, `ziyade2_sina.js`); `bitir.sh`.

**Alt klasörler:**

| Klasör | Dosya | Boyut | İçeriği |
| :-- | --: | --: | :-- |
| `__pycache__/` | 31 | 509 KB | Derleme artıkları |
| `agac/` | 13 | 133 KB | Ağaç metinleri (`000.txt` … `1530.txt`) |
| `apacik_kitap/` | 17 | 235 MB | 8 cilt, her biri html + pdf (`cilt_1` … `cilt_8`) |
| `kategori/` | 5 | 19 KB | `01.txt` … `05.txt` |
| `kok_kitabi/` | 52 | 1,3 GB | `cilt_0..9.pdf`, `KITAP_DURUMU.json`, `OLCU.json`, `REF.json`, `SINAMA_SONUCU.json`, `KOK_KITABI_ZIYADELERI.md`; `gecici/` altında 37 dosya (`cilt_0..17` html/pdf, `tasma.html`; 823 MB) |
| `lugat_atlas/`, `lugat_atlas_2/` | 38 + 38 | 9,9 + 9,7 MB | Atlas görselleri (37 webp + ATLAS.json); iki nüsha |
| `lugat_kapak/`, `lugat_kapak_2/` | 4 269 + 5 309 | 39 + 49,5 MB | Lügat kapak webp'leri (`0_1.webp`, `0_1_k.webp` …); iki nüsha |
| `lugat_sayfalari/`, `lugat_sayfalari_2/` | 5 904 + 7 259 | 143 + 376 MB | Lügat sayfa webp'leri; iki nüsha |
| `mushaf/` | 20 | 2,1 MB | `FATIHA_MIHENK.md`, `RAPOR.md`, `OLCUM_CIKTISI.txt`, `anahtar.json`, 3 okuyucu testi; `uc_boyut/` (13: münâsebet geometrisi, okuma sayfası 1,5 MB, şekiller) |
| `mustak_listesi/` | 1 661 | 73 MB | Kök başına bir müştak tablosu JS dosyası (`ءبب.js` … `يوم.js`) |
| `suallesmis/` | 549 | 7,4 MB | Suâllendirilmiş kök sayfaları: 161 html + 160 json + 1 jsonl doğrudan, `taslak/` (217 json), `_yedek/` (10) |
| `tercume/` | 15 | 119 KB | `000.json` … `1545.json` |
| `tercume_ek/` | 3 | 32 KB | `000.json`, `130.json`, `250.json` |
| `yazi/` | 3 | 866 KB | Amiri-Bold.ttf, Amiri-Regular.ttf, OFL.txt |
| `yol_istikrasi/` | 25 | 6,1 MB | Gemini'ye okutulan yol istikrâsı: `BIRLESIK_VERISET.tsv`, `KULLIYAT_1/2.txt`, `TALIMAT.txt`, `YOL_CETVELI.md`; `TAM/` (6), `KALAN/` (4), `CIKTI/` (6), `SOHBET/` (4: ebb cevapları) |
| `zihin_haritasi_png/` | 5 | 13,4 MB | حكم, خلق, ضرب, علم zihin haritaları |

## VI. `munasebet_usulu/` — 47 dosya, 3,3 MB

16 doğrudan dosya: `USUL.md`, `USUL_MANA_ONCELIKLI.md` (26 KB), `FORMUL_DEFTERI.md`, `ILIMLER_SIRALI.md`, `MEANI_ILISKISI.md`, `MODERN_KAYNAK_LISTESI.md`, `MODERN_MATEMATIK.md`, `SEMA_GAYE_AGACI.md`, `KAYNAK_ARAMA_NAZM_SOYLEM.md`, `FATIHA_KARARLAR.json`, `FATIHA_KAYITLARI.json`, `ORNEK_83_DOLAYLI_GAYE.json`, `YON_SICILI.json`, `denetle.py`, `karar_denetle.py`, `sual_denetle.py`.
Alt klasörler: `KAYNAK_NOTLARI/` (4 md: Roberts 2012, Tsvilodub 2026, Tsipidi 2024, USLUP_REHBERI; `SEKILLER/` 14 png + FIHRIST), `KURAM/KAYNAK/` (4 md: USUL_V1, V2, V3, BIRLESIK), `zemin/` (8: alaka, korpus, tsipidi, tsvilodub, vektor, SONUC.md …).

---

## VII. İNTİZAM İÇİN GÖZE ÇARPAN HÂLLER

Bunlar padişahın tertibine sunulan gözlemlerdir; hiçbirine dokunulmamıştır (F 3-I 379).

1. **İkişer nüsha klasörler:** `lugat_atlas`/`lugat_atlas_2`, `lugat_kapak`/`lugat_kapak_2`, `lugat_sayfalari`/`lugat_sayfalari_2` (toplam 24 010 dosya, 740 MB).
2. **Etimoloji üç yerde:** `etimoloji/` (139 html), `kaynak/lugat/etimoloji/` (139 md), `kaynak/lugat/etimoloji/_taslak/` (139 md); aynı 139 kök adı.
3. **Cilt çoğaltması:** `apacik_kitap/` (8 cilt html+pdf, 235 MB), `kok_kitabi/` (`cilt_0..9.pdf`, 1,3 GB) ve `kok_kitabi/gecici/` (18 cilt pdf+html, 823 MB); ayrıca kökte `kuran_hikmetleri.pdf` (32 MB).
4. **Kök dizininde 31 dosya karışık durur** (derleme betikleri, görseller, veri JSON'u, PDF, HTML).
5. **`renk_sozluk.json` iki yerde** (kök ve `kaynak/sozluk/`, aynı 392 KB).
6. **Python artıkları:** beş `__pycache__/` klasörü (kök, `kok_manalari`, `uc_boyut`, `lugat_ajan`, `turetme_motoru`, `ontoloji_eslestirme`; 69 dosya).
7. **`kok/` tek dosyalı klasör** (`صبر.html`); `kaynak/lugat/pilot/` de صبر pilotudur.
8. **`kelime_kaydi/kuranda_yok/kelimeler/` içinde adı bozuk dosyalar:** `ERROR.json`, `NULL.json` (246 KB), `adsiz.json`, `concept_….json`, `become_happy.json` ve Arapça olmayan adlar.
9. **`_yedek`, `_eski_sualler`, `gecici`, `_taslak` adlı klasörler:** `suallesmis/_yedek/` (10), `talebe_sualleri/veritabani/_eski_sualler/` (6), `kok_kitabi/gecici/` (37), `kaynak/lugat/etimoloji/_taslak/` (139). Not: CLAUDE.md § 1 madde 95 "`yedek/` dizini yoktur ve açılmayacaktır" der; bunlar o ada sahip değil ama aynı işi görür.
10. **Sure verisi dört yerde:** `kaynak/sure/` (114 json), `sureler/` (114 klasör), `nazm_elle/` (114), `html_grafikler/sureler/` (114), `kaynak/mecalis/sureler/` (114), `kaynak/tafseer/elmalili/` (114).
11. **Büyük dosya kalemleri:** `kok_manalari/lugat_sayfalari_2` 376 MB, `kok_kitabi/cilt_*.pdf` toplam ≈ 460 MB, `kok_kitabi/gecici` 823 MB, `apacik_kitap` 235 MB, `kelime_kaydi/kuranda_yok` 385 MB.
12. **Telif ve lisans notu taşıyan veri:** `veri_harici/eyupipler` (lisans dosyası yok), `veri_harici/acikkuran` (CC BY-NC-SA 4.0), `kaynak/lugat/arabic_ontology` (README: dağıtılamaz; `Concepts.csv` ve `Relations.csv` `kaynak/` kökünde duruyor).
