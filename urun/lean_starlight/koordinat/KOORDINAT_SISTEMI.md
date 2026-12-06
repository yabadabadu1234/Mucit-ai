# Starlight Kafesi: hesap meselesinin koordinat sistemi

Suâl: Meselenin (oda, sayı, işlem, adım, hedef tarihi) bütün unsurlarını kayıpsız taşıyan ve çözmeyi kolaylaştıran koordinat sistemi nedir?

Bölgeler (hepsi birbirine dik; her bölgenin içindeki eksenler de birbirine dik):
1. İşlem bölgesi, 4 eksen: topla, çıkar, çarp, böl. Komutta tek eksen yanar.
2. Hücre bölgesi, 48 eksen. Kaynak1, kaynak2, yazılan birer birim vektördür. Odaların adı değişmez-simetri olduğundan bölüm uzayında tek eksen kalır: doluluk |S| ≤ 48.
3. Sayı bölgesi iki haritalıdır: doğrusal harita (x ∈ 1..sinir; topla ve çıkar burada ÖTELEME) ve çarpımsal harita (asal üs eksenleri; çarp ve böl burada ÖTELEME).
4. Tarih bölgesi: hedef bayrakları, yalnız 0'dan 1'e geçer.
5. Zaman ekseni: adım 0..4096.

Yasallık şartları haritalarda geometridir: çıkar yarı-uzay (b < a); bölme koni (üs farkı ≥ 0); çarpma ve toplama, geçerli bölgeyi kesen yarı-uzay (Σ eᵢ ln pᵢ ≤ ln sinir; 1 ≤ x ≤ sinir).

## Doğrulama (koordinat/dogrula.py)
- 122 844 (işlem, a, b) üçlüsünde (sinir 7…120) harita hesabı ile Lean `islemSonucu`: sapma 0.
- 3000 rastgele ve 1500 geçerli program (48 oda, 47 977 adım): tam 48×sinir durum matrisi Lean koşusu ile bire bir: sapma 0.

## Ölçülen yapı (koordinat/gecis_sayisi.py, 120 örnek, sinir 40)
En kısa programlarda iki haritanın arası geçiş sayısı: 0 → 16, 1 → 66, 2 → 27, 3 → 11. Tek ailenin (yalnız +,− yahut yalnız ×,÷) mutlak asgarîyi verdiği örnek 16, vermediği 104. Yani güçlük iki haritanın yapışmasında toplanıyor ve bu örneklerde en çok üç geçiş görüldü. Bu ölçü zemin hakikat aramasından alınmıştır, çözüm usulü değildir.

## Resim: koordinat/KOORDINAT_SISTEMI.png
Örnek yol (başlangıç {3}, hedef {11, 28}, sinir 30, 2 oda) Lean kuralıyla koşturularak doğrulandı: 3÷3=1, 3+1=4, 4+3=7, 7×4=28, 28÷7=4, 7+4=11; sonuç odalar [11, 4].
