# Kur'ân Hikmetleri Klasörünün Haritası

Bu harita, klasördeki her ana bölümün hangi mertebeye ait olduğunu, onu neyin ürettiğini ve kimin okuduğunu söyler. Düzenin kaidesi `kitap_destek/kok_manalari/KOK_KAIDELERI.md` içindeki 429. kaidedir. Haritada yeri olmayan dosya yetim sayılır; yeni bir klasör açan, onun satırını da bu haritaya yazar.

## Altı mertebe

| Mertebe | Mahiyeti | Hükmü |
| :-- | :-- | :-- |
| Menba | Dışarıdan gelen ham asıl yahut bir ajanın ham çıktısı | Tek nüsha tutulur, el sürülmez |
| Defter | Her kökün ve her kelimenin tek kaydı | Yalnız âletle yeniden kurulur; kusur burada yahut menbada giderilir |
| Eser | Bizim yazdığımız kök maddeleri, etimoloji maddeleri, sure notları ve usul yazıları | Elle yazılır; tek yeri vardır |
| Neşir | Defterden ve eserden üretilen sayfa, resim ve kitap | Elle düzeltilmez, yeniden üretilir |
| Âlet | Üreten, süzen ve denetleyen betikler | Her neşrin bir âleti bulunur |
| Kanun | Kaideler, talimatlar ve bu harita | Hükmü değişen kaide açıkça yazılır |

## Ana klasörün kendisi

| Dosya | Mertebe | Üreten | Okuyan |
| :-- | :-- | :-- | :-- |
| `00_FIHRIST.md` | Eser | Elle | `derle.py`, deponun `README.md` dosyası |
| `kuran_hikmetleri_kitap.html`, `kuran_hikmetleri.pdf` | Neşir | `derle.py` (`derleme_yapilandirma.json` ile) | Site; yayımdaki ana sayfa budur |
| `kuran_hikmetleri_lugat.html`, `etimoloji/*.html` | Neşir | `derle.py` | Site |
| `kuran_hikmetleri_elif_cuzu.html`, `elif_cuzu/` | Neşir | Üreteni depoda bulunamadı | Site |
| `kategori_yerlesim.html`, `kok_agi.html`, `konu_haritasi.html` | Neşir | Aynı adlı `.py` betikleri | Site |
| `kok_kategori.html` | Neşir | `kategori_sayfa.py` | Site |
| `kok_illiyet.html` | Neşir | `illiyet/sayfa.py` | Lügat sayfası |
| `grafikler/`, `html_grafikler/` | Neşir | `grafik_uretici.py` | Kitap sayfası |
| `kok/صبر.html` | Neşir | `kok_sayfasi.py` (eski pilot; yalnız bu kök) | Lügat sayfası |
| `nazm_blok.json` | Neşir | `nazm_uret.py` (`nazm_elle/` ile) | Kitap sayfası |
| `renk_sozluk.json` | Defter | Üreteni depoda bulunamadı | `renk.js` (site), `turetme_motoru/kelime_kaydi.py` |
| `renk.js`, `sanal.js` | Âlet | Elle | Site |
| Kalan `.py` dosyaları | Âlet | Elle | Yukarıdaki neşirler |

## Alt klasörler

| Klasör | Mertebe | Not |
| :-- | :-- | :-- |
| `kaynak/` | Menba | Sure metni, tefsir, lügat ham asılları (`lugat/ham/`), Mekâyîs, Şâmile metinleri. `kaynak/sozluk/kelimeler.json` ise `sozluk_uret.py`nin neşridir. `kaynak/lugat/etimoloji/` mühürlü etimoloji maddeleridir (eser); `_taslak/` yalnız henüz mühürlenmemiş taslakları tutar |
| `veri_harici/` | Menba | Dışarıdan alınmış morfoloji ve meal verisi; lisansları `README.md`de |
| `kelime_kaydi/` | Defter | `kuranda_var/kokler/` Kur'ân'daki 1.661 kökün tek kaydı; `kuranda_yok/` Kur'ân'da geçmeyen kökler ve kelimeler. Üreten: `kitap_destek/turetme_motoru/kelime_kaydi.py` ve `kok_sadelestir.py` |
| `kitap_destek/lugat_ajan/` | Menba ve âlet | `tercume/` ve `kirp/` ajanların ham çıktısıdır; kök kaydındaki `ek_lugat` alanı bunlardan kurulur. Ajanlar bu dosyalara bakarak kaldıkları yerden devam eder; bu yüzden silinmez |
| `kitap_destek/kok_manalari/suallesmis/` | Eser ve neşir | Kök maddeleri: `taslak/` → `kok_sayfasi_denetle.py` → `<kök>.json` ve `<kök>.html` |
| `kitap_destek/kok_manalari/apacik_kitap/` | Neşir | Apaçık Türkçe Baskı; üreten `apacik_kitap.py` (`kok_kitabi.py`yi kütüphane olarak kullanır) |
| `kitap_destek/kok_manalari/kok_kitabi/` | Neşir | Kök atlasının önceki baskısı (24 Kasım); akıbeti padişahın kararını bekler |
| `kitap_destek/kok_manalari/lugat_sayfalari_2/`, `lugat_kapak_2/`, `lugat_atlas_2/` | Neşir | Lügat resimleri; üreten `lugat_sayfa.py`, `lugat_kapak.py`, `lugat_atlas.py`; okuyan `kok_uzayi.html` ve `kavram_uzayi.html` |
| `kitap_destek/kok_manalari/mustak_listesi/` | Neşir | Üreten `zihin_haritasi.py`; okuyan `zihin_haritasi.html` ve `kavram_uzayi.html` |
| `kitap_destek/kok_manalari/yol_istikrasi/` | Menba ve eser | Gemini'ye giden parçalar (`KULLIYAT_*`, `KALAN/`), ham cevaplar (`CIKTI/`, `SOHBET/`), birleşik veri ve `YOL_CETVELI.md` |
| `kitap_destek/kok_manalari/agac/`, `kategori/`, `tercume/`, `tercume_ek/` | Defter | Kök esas manaları ve kategori ağacı; `agac/` dosyalarını `agac_oku.py` ve `kok_sadelestir.py`, `tercume/` ve `tercume_ek/` dosyalarını `topla.py` okur |
| `kitap_destek/turetme_motoru/` | Âlet | Defteri kuran ve müştak türeten motor; verisi `veri/README.md`de |
| `kitap_destek/talebe_sualleri/` | Âlet ve eser | Ajan döngüsü ve kaideleri `KAIDELER.md`de |
| Diğer `kitap_destek/` klasörleri | Eser ve âlet | Usul defterleri, denemeler ve gösterimler |
| `sureler/<no>-<ad>/` | Eser | Her surenin notları (`sure.md` ve ekleri) |
| `munasebet_usulu/`, `zaruret_zinciri/`, `sorular/`, `lugat_verisi/` | Eser | Usul yazıları, zaruret zinciri, sorular ve işaretli lügat paketleri |
| `illiyet/`, `a3_uret/`, `aws/` | Âlet | İlliyet ölçüsü ve sayfası, A3 baskı yazıcısı, AWS başlatıcısı |
| `ornek/` | Neşir | Ankebût 35 ezber sayfası denemeleri |

## Kararı bekleyenler

- `kitap_destek/kok_manalari/kok_kitabi/` içindeki atlas PDF'leri: Apaçık Türkçe Baskı atlasın yerini aldıysa kaldırılır.

## Karara bağlananlar

- `kaynak/Concepts.csv` ve `kaynak/Relations.csv` (Arabic Ontology): padişahın kararıyla yerinde kalır (12 Aralık 2026).
- `kelime_kaydi/kuranda_yok/kokler/` içindeki yanlış ayrılmış ve yanlış adlı kökler asıl köklerine katıldı (12 Aralık 2026); taşınamayan kayıtlar `kelime_kaydi/yanlis_kok_arsivi/_yerlesim_defteri.json` içindedir.
- `kitap_destek/kok_manalari/SAYFA.json`, `KAPAK.json` ve `kucuk_sayfa.py`: eski lügat resmi nesline aitti, hiçbir şey okumuyordu; padişahın izniyle silindi (12 Aralık 2026). Yerlerini `SAYFA2.json`, `KAPAK2.json` ve `lugat_kapak.py` tutar.
