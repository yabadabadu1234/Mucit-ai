# Sahneden manaya kayma yolları hangileridir ve kaç kökte görülür?

Cevap: 216 kökün 2101 mana kolu Gemini'ye okutulmuş ve yola göre tasnif ettirilmiştir (ham veri: `BIRLESIK_VERISET.tsv`; altı ham çıktı: `CIKTI/`). Her çıktının ilk satırındaki "okunan kök sayısı" dosyadaki kök sayısıyla ve çıktıdaki farklı kök sayısıyla birebir tutmuştur (109, 107; 75, 52, 59, 30).

| Yol | Görüldüğü kök | Satır | Hüküm |
| :-- | --: | --: | :-- |
| duyudan manevîye | 191 | 591 | kaide |
| sebepten neticeye | 126 | 231 | kaide |
| hareket benzerliği | 118 | 250 | kaide |
| şekil benzerliği | 108 | 215 | kaide |
| özelleşme | 104 | 183 | kaide |
| özel ada geçiş | 81 | 99 | kaide |
| maddeden âlete | 60 | 99 | kaide |
| ödünçten | 58 | 70 | kaide |
| maddeden mahalle | 52 | 67 | kaide |
| maddeden zamana | 29 | 40 | kaide |
| maddeden fâile | 26 | 35 | kaide |
| genelleşme | 21 | 25 | kaide |
| zıddına | 19 | 29 | kaide |
| ses değişimi (ibdâl) | 12 | 15 | kaide |
| parçadan bütüne | 5 | 6 | kaide |
| neticeden sebebe | 2 | 3 | kaide |
| BELİRSİZ | 97 | 136 | yol değil; Gemini'nin yola bağlayamadığı satır |
| METİN BOŞ | 7 | 7 | kaynakta metni olmayan kök |

Tespitler:
- Tasnif **istikrâîdir**: yol sayısı 16'dır, yeni yol çıkarsa eklenir.
- Gemini yalnız talimattaki örnek yolları kullanmıştır (18 farklı ad); ayrıca "duyudan manevîye" 591 satırla fahiş yoğundur, yani bu yol muhtemelen çok geniş bir torba olmuştur. Bu yol alt yollara bölünmeden kaide diye sunulmamalıdır.
- Tek kökte görülen yol kalmamıştır; en az görülen iki kökte (neticeden sebebe) kalmıştır. Dolayısıyla "özel" damgalı yol yoktur ve bu da Gemini'nin yolları ortak adlara toplamasının neticesi olabilir.
- Gemini'nin her satırı kaynak cümleye gerçekten bağladığı örneklem yoklanmadan doğru sayılmaz.
