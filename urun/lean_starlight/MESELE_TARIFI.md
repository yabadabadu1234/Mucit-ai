# MESELENİN TAM TARİFİ (HesapUzayi.lean'in aslından, satır satır okunarak)

Suâl: Bu meselenin bütün unsurları nelerdir ve en az adımlı program hangi şartlar altında aranır?

1. Odalar: tam 48 oda vardır (`Oda = Fin 48`); her oda ya boştur ya bir tabiî sayı taşır.
2. Vazife: `baslangic` listesi 1 ile 48 arası eleman taşır; her eleman 1..sinir aralığındadır; tekrar eden sayı olabilir; `hedef` listesi boş olamaz, elemanları 1..sinir aralığındadır.
3. Başlangıç hâli: i. başlangıç sayısı i. odaya konur; kalan odalar boştur. Yani başlangıçta sayı adedi 48 olabilir ve bütün odalar dolu olabilir.
4. Komut: (işlem, kaynak1, kaynak2, yazılan). Kaynak odalar dolu olmalıdır; iki kaynak aynı oda olabilir; sonuç `yazılan` odaya yazılır ve o odanın eski değeri ÜZERİNE YAZILARAK yok olur (kaynak odası olsa bile).
5. İşlemler: topla (sonuç ≤ sinir), çıkar (ikinci < birinci, sonuç ≥ 1), çarp (sonuç ≤ sinir), böl (ikinci > 0, tam bölünür). Sonuç 1..sinir dışına çıkarsa komut geçersizdir.
6. Geçerli çözüm: komut sayısı ≤ 4096 ve her hedef, başlangıç listesinde YAHUT çalışma boyunca üretilmiş herhangi bir sonuçta bulunur (sonuç sonradan ezilse de sayılır).
7. En az süre: geçerli çözümlerin en kısasının komut sayısı.
8. Lean denkliği (`oda_eleme_yeter`): ara model, yani odasız ve sınırsız tarihçeli `Ulasilir`, ancak `baslangic.length + adım ≤ 48` iken gerçek meseleyle denktir.

## Ölçüm (gemini_sinama/gercek_bfs.py, gercek_bfs2.py)
Gerçek durumlar üzerinde (üzerine yazma dâhil) geniş-önce arama, sınırsız tarihçeli modelle karşılaştırıldı:
- Rahat odalarda (oda 3-5, rastgele başlangıç/hedef): 250 örnekten 0 ayrılık.
- Dar odada (oda 2, sinir 30, 2-3 hedef): 60 örnekten 25'inde gerçek asgarî adet sınırsız modelden BÜYÜK (meselâ başlangıç {1}, hedef {27,29,6}: sınırsız 6, gerçek 8).
Hüküm: Sınırsız tarihçeli model (paylaşım yarı-halkası ve Ulasilir) gerçek meselenin ALT SINIRIDIR; oda sığmayınca gerçek değerden küçük çıkar. 48 odalı hakikî mesele, odaların dolması ve üzerine yazma unsurunu zorunlu olarak taşır.
