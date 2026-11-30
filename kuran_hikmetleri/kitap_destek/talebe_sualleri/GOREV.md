# Talebe suâlleri görevi

## İki ajan, iki iş
1. **Talebe ajanı (alt ajan).** Kitabın (`kuran_hikmetleri/kitap_destek/kok_manalari/apacik_kitap/cilt_N.pdf`) her sayfasını, sıradan halktan, meraklı, aç bir ilim talebesi olarak okur ve **her sayfa için en az 100 suâl** yazar. Suâller sayfanın satır satır okunmasından doğar; sayfayı geçmeden önce sorulur.
2. **Antigravity (düzenleyici).** Gelen suâllere kitabın cevap vermesini sağlamak için **veriyi** düzenler (kök dosyaları, düzeltme dosyaları, üretici kod). Sualleri kendisi yazmaz.

Kimseye müdahale edilmez; iki ajan kendi işini kendisi yürütür.

## Ağır yasaklar
- Kitaptaki hiçbir metni suâle cevap diye uydurmak yasaktır; cevap yalnız veriden gelir, veride yoksa suâl "cevapsız" diye kaydedilir ve veriye eklenmesi gerekenler yazılır.
- Hiçbir şey silinmez; taşınır, yeniden tertiplenir (CLAUDE.md 3-I 179, 379).
- Şifre, jeton ve giriş bilgisi hiçbir dosyaya yazılmaz.

## Suâllerin kaydı (unutulmaz)
Her sayfa bitince **veritabanına kaydedilir ve commit edilir**:
`kuran_hikmetleri/kitap_destek/talebe_sualleri/veritabani/cilt_<N>/sayfa_<NNNN>.json`

Biçim (bir sayfa = bir dosya):
```json
{
  "cilt": 1, "sayfa": 1,
  "sualler": [
    {"no": 1, "baslik": "Üst Başlık", "sual": "…", "cevap": null, "durum": "cevapsız", "veri_islemi": null}
  ]
}
```
- `durum`: `cevapsız` · `cevaplandı` · `veriye muhtaç`.
- `cevap`: yalnız kitapta (veride) bulunan metinle verilir; kaynak adres `kaynak` alanında.
- `veri_islemi`: Antigravity cevap için veride ne yaptı (hangi kök dosyası, hangi alan).
- Bir `INDEKS.json` dosyası cilt ve sayfa başına suâl sayısını ve durum sayılarını tutar.

## Örnekler (formatı buradan al)
`ORNEKLER/cilt_1_sayfa_1_3_derin_sualler.pdf` ve `ORNEKLER/cilt_1_talebe_sualleri_ilk_bolum.pdf`: sayfa başına 52 suâl, "S1 · Üst Başlık" gibi başlıklı kartlar. Bunlar örnektir; **en az 100** suâl istenir ve suâller sayfanın her parçasına (tablo, başlık, kutu, meal, türev satırı) dağılır.

## Önce test
Süreç başlamadan evvel: 3 yeni suâl yazılır, cevaplanır; çıktı padişaha sunulur. Padişah "başla" demeden tam süreç başlamaz.
