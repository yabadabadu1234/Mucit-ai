# Kök sayfası vazifesi (F 3-I 421, 422)

Depo: Mucit-ai. Çalışma klasörü: `kuran_hikmetleri/kitap_destek/kok_manalari/`.

**Vazife:** Verilen kök için bir kök sayfası yazılacak. Sayfa, padişahın emsali olan `suallesmis/دكك.json` ve `suallesmis/فلح.json` sayfalarının aynı yapısındadır. Önce o iki dosyayı baştan sona oku; yazacağın sayfa aynı üslûpta, aynı bölüm sırasında ve aynı derinlikte olacak.

## Adımlar

1. `python3 kok_sayfasi_taslak.py <kök>` çalıştır. `suallesmis/taslak/<kök>.json` dosyası oluşur. İçinde kaynaktan **aynen alınmış** bölümler (Mekâyîs, Cebel, lügat maddeleri) ve `YAZILACAK` yazan **senin yazacağın** bölümler vardır.
2. Kök kaydını (`kuran_hikmetleri/kelime_kaydi/kuranda_var/kokler/<kök>.json`) baştan sona oku. Yazacağın bölümler yalnız bu kaydın içindeki bilgilerden kurulur.
3. `YAZILACAK` bölümlerini aynı dosyada doldur. Doldurulacak alan `sual`, `cevap`, `kaynak`dır; `baslik_suali` de yazılır. Otomatik bölümlere ve `rol`, `otomatik` alanlarına dokunma.
4. `python3 kok_sayfasi_denetle.py <kök>` çalıştır. Çıktı `KABUL` olana kadar kusurları gider. `KABUL` olunca sayfa `suallesmis/<kök>.json` ve `.html` olarak kendiliğinden yazılır.
5. `git add suallesmis/<kök>.json suallesmis/<kök>.html suallesmis/taslak/<kök>.json` ve `git commit` (kendin commit et).

## Yazacağın bölümler

| rol | suâl | cevap |
| :-- | :-- | :-- |
| başlık | Kökün asıl bilmecesini soran tek suâl, sonunda kökün harfleri parantezle: `Felâh ile fellâh aynı kökten midir? (ف-ل-ح)` | — |
| sahne | «Bu kök hangi sahneden doğmuştur?» yahut buna benzer, kökün sahnesini soran suâl | Mekâyîs ve Cebel'in söylediği tek sahneyi, ikisine dayanarak anlat |
| dallanma | «Bu tek sahneden hangi anlamlar dallanır?» (değişmez) | Anlamların hangi dallara ayrıldığını, kök kaydındaki esas manalara, Mekâyîs'e ve lügatlere dayanarak say |
| asıl hüküm | Kökün kendi meselesini soran suâl (örnek: «Kur'ân'daki "felâh" bekâ mıdır, yoksa kurtuluş mu?») | Kök kaydında hangi ihtilâf, ikilik yahut incelik varsa onu açıkla; kök kaydında böyle bir şey yoksa kökün Kur'ân'daki en dikkat çeken kullanımını soran suâl kur |
| asıllık | Kelime yahut kök Arapça mıdır, başka dilden mi gelmiştir? | `vikisozluk_etimolojiler` ve EtymArab'ın dediğini, kaynağın söylediği kadar yaz; iki kaynak ayrışıyorsa ikisini yan yana bırak, hüküm verme |
| yelpaze | «Bu kökün Arapçadaki mânâ yelpazesi nedir?» (değişmez) | EtymArab'ın `kok_maddesi_tr` ve `anlam_tayfi_en` alanındaki mânâları Türkçe say |
| Zemahşerî | «Zemahşerî bu kökü nasıl açıklar?» (değişmez) | `zemahseri.hakikat` ve `zemahseri.mecaz` alanlarını Türkçeleştir; önce hakîkî kullanımları, sonra mecâzı say |

## Yazı kaideleri

- **Üslûp:** Osmanlıca, Mehmed Âkif ciddiyetinde; kurulu, yerli yerinde, çeviri kokmayan cümleler. Hüküm cümleleri müderris nesriyle yazılır. Kırık, devrik, makine çevirisi kokan cümle yazma. Mastar ekini kesip sıfat-fiil eki yapıştırma gibi mekanik kelime üretme.
- **Kaynakta olmayan şey yazılmaz.** Müellife, esere, âlime yapılan atıf yalnız kök kaydında görünüyorsa yazılır. Bilmediğin bir şeyi uydurma; kayıtta olmayan bilgi sayfaya girmez.
- **Her bölüm bir suâlin cevabıdır.** Suâl doğal bir Türkçe cümledir ve tek meseledir. Cevap sualin doğrudan karşılığıdır.
- Bölüm sırası taslaktaki sıradır; sırayı değiştirme, bölüm ekleme ve çıkarma. **Kökün müştaklarını ve kalıplarını, kökün sınıfını ve söylenişini yazma**: bu iki bölüm istenmez. Kur'ân'da hangi kelimenin kaç kere geçtiğini de yazma.
- Her bestelenen bölüm en az 60 kelimedir (yelpaze 25). Kaynak etiketi (`kaynak`) hangi alanlardan yazdığını söyler: `Mekâyîs; Cebel`, `Zemahşerî (çeviri)`, `EtymArab` gibi.
- Arapça kelimeyi çevirmeden bırakma; ilk geçtiği yerde Arapçası parantezle kalabilir.
- **Yalnız ücretsiz model; High düzey asla.** Şifre ve giriş bilgisi hiçbir dosyaya yazılmaz.

Bitince kısa bir cümleyle `KABUL` çıktısını yaz; başka rapor yazma.
