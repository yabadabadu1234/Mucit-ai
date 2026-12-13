# Kur'ân Hikmetleri Klasörünün Haritası

Bu harita, klasördeki her ana bölümün hangi mertebeye ait olduğunu, onu neyin ürettiğini ve kimin okuduğunu söyler. Düzenin kaidesi `kanun/KOK_KAIDELERI.md` içindeki 431. kaidedir. Haritada yeri olmayan dosya yetim sayılır; yeni bir klasör açan, onun satırını da bu haritaya yazar.

## Altı mertebe

Klasörün kökü sitenin vitrinidir; yayımlanan sayfalar burada durur ki adresleri değişmesin. Geri kalan her şey, mertebesinin adını taşıyan altı klasörden birindedir.

| Klasör | Mertebe | Mahiyeti | Hükmü |
| :-- | :-- | :-- | :-- |
| `kanun/` | Kanun | Kaideler ve talimatlar; bu harita ise vitrinde durur | Hükmü değişen kaide açıkça yazılır |
| `menba/` | Menba | Dışarıdan gelen ham asıl yahut bir ajanın ham çıktısı | Tek nüsha tutulur, el sürülmez |
| `defter/` | Defter | Her kökün ve her kelimenin tek kaydı | Yalnız âletle yeniden kurulur; kusur burada yahut menbada giderilir |
| `eser/` | Eser | Bizim yazdığımız kök maddeleri, etimoloji maddeleri, sure notları ve usul yazıları | Elle yazılır; tek yeri vardır |
| `nesir/` | Neşir | Defterden ve eserden üretilen sayfa, resim ve kitap | Elle düzeltilmez, yeniden üretilir |
| `alet/` | Âlet | Üreten, süzen ve denetleyen betikler | Her neşrin bir âleti bulunur |

## Yol defteri

Her bölümün adresi `alet/yollar.py` dosyasında bir kere yazılmıştır. Betikler adresi oradan alır; bir klasör yer değiştirirse yalnız bu dosya düzeltilir. Bir betik yol defterine şu iki satırla bağlanır:

```python
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
```

Bundan sonra `Y.KELIME_KAYDI`, `Y.KAYNAK`, `Y.KOK_MADDELERI` gibi adlar kullanılır. Yeni bir klasör açılırsa adı önce yol defterine, sonra bu haritaya yazılır.

## Vitrin (klasörün kökü)

| Dosya | Mertebe | Üreten | Okuyan |
| :-- | :-- | :-- | :-- |
| `00_FIHRIST.md` | Eser | Elle | `alet/derle.py`, `alet/grafik_uretici.py`, `alet/konu_haritasi.py` (sûre cetveli), deponun `README.md` dosyası. Kimlik düzenini ve sûre cetvelini tutar; konu dizini menbadadır |
| `kuran_hikmetleri_kitap.html`, `kuran_hikmetleri.pdf` | Neşir | `alet/derle.py` (`alet/derleme_yapilandirma.json` ile) | Site; yayımdaki ana sayfa budur |
| `kuran_hikmetleri_lugat.html`, `etimoloji/*.html` | Neşir | `alet/derle.py` | Site |
| `kuran_hikmetleri_elif_cuzu.html`, `elif_cuzu/` | Neşir | Üreteni depoda bulunamadı | Site |
| `kategori_yerlesim.html`, `kok_agi.html`, `konu_haritasi.html` | Neşir | `alet/` altındaki aynı adlı `.py` betikleri | Site |
| `kok_kategori.html` | Neşir | `alet/kategori_sayfa.py` | Site |
| `kok_illiyet.html` | Neşir | `alet/illiyet/sayfa.py` | Lügat sayfası |
| `grafikler/`, `html_grafikler/` | Neşir | `alet/grafik_uretici.py` | Kitap sayfası |
| `kok/صبر.html` | Neşir | `alet/kok_sayfasi.py` (eski pilot; yalnız bu kök) | Lügat sayfası |
| `nazm_blok.json` | Neşir | `alet/nazm_uret.py` (`eser/nazm_elle/` ile) | Kitap sayfası |
| `renk_sozluk.json` | Defter | Üreteni depoda bulunamadı | `renk.js` (site), `alet/turetme_motoru/kelime_kaydi.py` |
| `renk.js`, `sanal.js` | Âlet | Elle | Site |
| `HARITA.md` | Kanun | Elle | Klasörde çalışan herkes |

Betikler klasörün kökünden çalıştırılır; meselâ `python3 alet/derle.py`.

## Kanun

| Dosya | Not |
| :-- | :-- |
| `kanun/KOK_KAIDELERI.md` | Kök çalışmasının yürürlükteki kaideleri, dokuz bâb hâlinde; baştaki fihrist bâbları, her kaidenin altındaki satır sonradan dokunan kaideleri gösterir. Deponun `CLAUDE.md` dosyası buraya atıf yapar |
| `kanun/ANLIK_KAIDELER_ARSIVI.md` | Bir günün meselesi için konmuş kaidelerin (380–399) arşivi, üç bâb hâlinde |
| `kanun/KATEGORI_AGACI.md`, `kanun/KOK_UZAYI_ZIYADELER.md`, `kanun/USUL_TEKLIFLERI.md` | Kategori ağacının, kök uzayı ziyadelerinin ve usul tekliflerinin hükümleri |

## Menba

| Klasör | Not |
| :-- | :-- |
| `menba/kaynak/` | Sure metni, tefsir, lügat ham asılları (`lugat/ham/`), Mekâyîs, Şâmile metinleri. `menba/kaynak/sozluk/kelimeler.json` ise `alet/sozluk_uret.py`nin neşridir. `Concepts.csv` ve `Relations.csv` Arabic Ontology verisidir. `konu_dizini/` bir meâlin konu fihristidir, `alet/konu_haritasi.py` okur; `zaruret_zinciri_sohbeti/` eski zaruret zincirinin çıktığı sohbetin ham dökümüdür |
| `menba/veri_harici/` | Dışarıdan alınmış morfoloji ve meal verisi; lisansları `README.md`dedir |
| `menba/lugat_ajan_ciktisi/` | `tercume/` ve `kirp/` ajanların ham çıktısıdır; kök kaydındaki `ek_lugat` alanı bunlardan kurulur. Ajanlar bu dosyalara bakarak kaldıkları yerden devam eder; bu yüzden silinmez |
| `menba/yol_istikrasi/` | Gemini'ye giden parçalar (`KULLIYAT_*`, `KALAN/`), ham cevaplar (`CIKTI/`, `SOHBET/`), birleşik veri ve `YOL_CETVELI.md` |

## Defter

| Klasör | Not |
| :-- | :-- |
| `defter/kelime_kaydi/` | `kuranda_var/kokler/` Kur'ân'daki 1.661 kökün tek kaydıdır; `kuranda_yok/` Kur'ân'da geçmeyen kökleri ve kelimeleri, `yanlis_kok_arsivi/` ise katılan köklerin yerleşim defterini tutar. Üreten: `alet/turetme_motoru/kelime_kaydi.py` ve `kok_sadelestir.py` |
| `defter/kok_esas/` | Kök esas manaları (`KOK_ESAS_MANALARI.*`; okunur defter harf bâblarına ayrılmıştır ve `alet/kok_manalari/topla.py --yalniz-md` ile JSON'dan yazılır), kök bölüşümü, kategori ağacı (`agac/`, `kategori/`), tercümeler (`tercume/`, `tercume_ek/`) ve kısa anlam, edat ve türev düzeltmeleri. `agac/` dosyalarını `alet/kok_manalari/agac_oku.py` ve `kok_sadelestir.py`, `tercume/` ve `tercume_ek/` dosyalarını `alet/kok_manalari/topla.py` okur |

## Eser

| Klasör | Not |
| :-- | :-- |
| `eser/sureler/<no>-<ad>/` | Her surenin notları (`sure.md` ve ekleri) |
| `eser/kok_maddeleri/` | Kök maddeleri: `taslak/` → `alet/kok_manalari/kok_sayfasi_denetle.py` → `<kök>.json` ve `<kök>.html` |
| `eser/etimoloji_maddeleri/` | Mühürlü etimoloji maddeleri; `_taslak/` yalnız henüz mühürlenmemiş taslakları tutar |
| `eser/munasebet_usulu/`, `eser/zaruret_zinciri/`, `eser/sorular/`, `eser/lugat_verisi/` | Usul yazıları, zaruret zinciri (eseri `DUZELTILMIS_ZINCIR.md`dir), sorular ve işaretli lügat paketleri. Uzun usul belgelerinin başında içindekiler vardır |
| `eser/nazm_elle/`, `eser/renk_elle/` | Nazım bloklarının ve renklerin elle yapılan düzeltmeleri. Nazm dosyalarında her blok ve her kelime bir satırdır; biçimi `alet/nazm_bicimle.py` korur |
| `eser/usul_denemeleri/` | Usul defterleri, denemeler ve gösterimler: `BAKARA_1-10_MUHUR.json` mühürlü örnek, `turetme_sablonu/`, `veled_graf/` ve diğerleri |

## Neşir

| Klasör yahut dosya | Not |
| :-- | :-- |
| `nesir/kok_uzayi.html`, `nesir/kavram_uzayi.html`, `nesir/zihin_haritasi.html` | Üreten `alet/kok_manalari/kok_uzayi_uret.py`, `kavram_uzayi.py` ve `zihin_haritasi.py`. Eski adresleri (`kitap_destek/kok_manalari/…`) yayın akışında yeni yerlerine yönlendirilir |
| `nesir/SAYFA2.json`, `KAPAK2.json`, `KAVRAM_UZAYI.json`, `yerlesim_onbellek.json`, `mustak_cizim.js` ve resimler | Yukarıdaki üç sayfanın verisi |
| `nesir/lugat_sayfalari/`, `lugat_kapak/`, `lugat_atlas/` | Lügat resimleri; üreten `alet/kok_manalari/lugat_sayfa.py`, `lugat_kapak.py` ve `lugat_atlas.py`; okuyan kök uzayı ve kavram uzayı sayfaları |
| `nesir/mustak_listesi/`, `nesir/zihin_haritasi_png/` | Üreten `alet/kok_manalari/zihin_haritasi.py`; okuyan zihin haritası ve kavram uzayı sayfaları |
| `nesir/apacik_kitap/` | Apaçık Türkçe Baskı; üreten `alet/kok_manalari/apacik_kitap.py` (`kok_kitabi.py`yi kütüphane olarak kullanır) |
| `nesir/kok_kitabi/` | Kök atlasının üretim kayıtları (`KITAP_DURUMU.json`, ölçü ve sınama dosyaları); `alet/kok_manalari/kok_kitabi.py` ciltleri buraya yazar |
| `nesir/ornek/` | Ankebût 35 ezber sayfası denemeleri |

## Âlet

| Klasör | Not |
| :-- | :-- |
| `alet/yollar.py` | Yol defteri |
| `alet/*.py` | Vitrindeki neşirlerin üreticileri (`derle.py`, `grafik_uretici.py` ve diğerleri) |
| `alet/kok_manalari/` | Kök kitabının, kök uzayının ve lügat resimlerinin üreticileri; `yazi/` Amiri yazı tiplerini, `mushaf/` mushaf dizgisini tutar |
| `alet/turetme_motoru/` | Defteri kuran ve müştak türeten motor; verisi `veri/README.md`dedir |
| `alet/lugat_ajan/` | Tercüme ve kırpma ajanlarının betikleri ve talimatları; çıktıları `menba/lugat_ajan_ciktisi/` altındadır |
| `alet/talebe_sualleri/` | Talebe suâlleri ajan döngüsü; kaideleri `KAIDELER.md`de, kayıtları `veritabani/` altındadır |
| `alet/illiyet/`, `alet/a3_uret/`, `alet/aws/` | İlliyet ölçüsü ve sayfası, A3 baskı yazıcısı, AWS başlatıcısı |

## Karara bağlananlar

- `menba/kaynak/Concepts.csv` ve `Relations.csv` (Arabic Ontology): padişahın kararıyla yerinde kalır (12 Aralık 2026).
- `defter/kelime_kaydi/kuranda_yok/kokler/` içindeki yanlış ayrılmış ve yanlış adlı kökler asıl köklerine katıldı (12 Aralık 2026); taşınamayan kayıtlar `defter/kelime_kaydi/yanlis_kok_arsivi/_yerlesim_defteri.json` içindedir.
- Eski lügat resmi nesline ait `SAYFA.json`, `KAPAK.json` ve `kucuk_sayfa.py` hiçbir şey okumuyordu; padişahın izniyle silindi (12 Aralık 2026). Yerlerini `nesir/SAYFA2.json`, `nesir/KAPAK2.json` ve `alet/kok_manalari/lugat_kapak.py` tutar.
- Klasör padişahın izniyle altı mertebeye taşındı (12 Aralık 2026). `kitap_destek/` klasörü dağıtıldı, "_2" ekli lügat klasörlerinin eki kaldırıldı, `suallesmis/` klasörünün adı `eser/kok_maddeleri/` oldu. Eski yerler git tarihinde aranır.
- Kök atlasının 24 Kasım baskısına ait on PDF (`nesir/kok_kitabi/cilt_0.pdf` ile `cilt_9.pdf` arası, 465 MB) Apaçık Türkçe Baskı yerini aldığı için padişahın izniyle kaldırıldı (12 Aralık 2026); nüshası git tarihindedir.
- Dosyaların iç nizamı padişahın izniyle yenilendi (12 Aralık 2026): kaide defterleri bâblara ayrıldı, fihristin sonundaki konu dizini ve zaruret zincirinin sohbet dökümü menbaya alındı, kök esas manaları harf bâblarına ayrıldı, uzun usul belgelerine içindekiler, nazm dosyalarına satır düzeni geldi. Usul nüshaları `USUL_V1.md`, `V2` ve `V3` cümle cümle `USUL_BIRLESIK.md` ile karşılaştırıldı; birleşik metinde bulunmayan on hüküm yerlerine eklendikten sonra üç nüsha padişahın izniyle kaldırıldı (13 Aralık 2026). Nüshaları git tarihindedir.
