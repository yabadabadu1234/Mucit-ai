# Gemini turları ve sınama defteri

## Tur 3 (GEMINI_TUR_03.txt)
Usul: zamana açılmış karışık tamsayılı doğrusal sistem (metabolik akı modeli): ikili mevcut ve akı değişkenleri, kütle korunumu, tek eylem, katalitik girdi yasaları, en az eylem amacı.
Sınama (gemini_sinama/milp_dene.py, scipy HiGHS, kapsamlı ölçü gemini_sinama/dogruluk.py):
- Doğruluk: rastgele 12 örnek (sınır 30, tavan 6): 12/12 kesin uyum, fark 0. Sistem denklik olarak doğru.
- Süre: [1]→[29,15] sınır 50/70/100 için 0,8/3,0/9,2 sn; [1]→[97,89] tavan 8: 78 sn; [2,3]→[133] sınır 150 tavan 6: 104 sn; [1]→[97,89,83] tavan 10: 170 sn aşıldı.
- Sorun 1: çözücü dal-sınır araması yapar (F 3-I 430 yasağı); 2: tavan önceden verilmek zorunda; 3: doğrusal gevşetme boşluğu büyük: ([1]→[29,15] tavan 6: 4,1 / gerçek 6; tavan 8: 2,867; [2,3]→[56]: 1,545 / 4; [1]→[37]: 2,0 / 5; [1]→[37,31]: 2,692 / 6).
