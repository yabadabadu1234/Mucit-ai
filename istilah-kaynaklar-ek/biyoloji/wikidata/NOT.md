# Wikidata ıstılahları (biyoloji)
- Adres: https://query.wikidata.org/sparql (21 Aralık 2026'da çekildi); sorgu betiği ilmin kökü ve usûl aşağıdadır.
- Lisans: CC0 1.0 (Wikidata'nın bütün yapılandırılmış verisi).
- Biçim: satır başına bir JSON (`wikidata_biyoloji_istilahlar.jsonl`): `id` (Q numarası) ve `satirlar` = [tür (label|alias|tarif), dil, metin]; diller tr, ota, ar, fa, en.
- Kayıt sayısı: 1829 madde. Dile göre madde sayısı: tr 1038, ota 6, ar 1579, fa 1178.
- Seçim usûlü: kök ilim maddesinden `subclass of` ile en çok üç basamak içindeki alanlar; bu alanlara `P2579` (studied by), `P1269` (facet of), `P279`, `P361` ile bağlı ve tr/ota/ar/fa dillerinden en az birinde etiketi olan maddeler. Kök: Q420. Üç basamak sınırı konuldu, zira sınırsız kapanış felsefede 98 675 alan döndürüp sorguyu zaman aşımına uğratıyordu.
- Bozukluk: yok; fakat kapsam eksiktir ve Wikidata'nın kapsamı kadardır. Osmanlıca (`ota`) karşılık çok azdır (en çok 6 madde), bu dil için Wikidata kâfi bir kaynak değildir.
