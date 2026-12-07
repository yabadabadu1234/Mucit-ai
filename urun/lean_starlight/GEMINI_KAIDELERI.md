# Gemini ile usul arama kaideleri (F 3-I 430)

Padişahın sözleri (özet değil, hüküm sayısıyla):

1. Hangi başlangıç ve hangi hedefler olursa olsun en az adımlı çözümü yüzde yüz bulan bir usul bulunana kadar Gemini ile konuşmaya devam edilir.
2. Padişah birkaç saat yoktur ve talimat veremez; Claude uyumaz, Gemini bitince kalkar, testlerini yapar, neticeye göre Gemini'yi yeniden yönlendirir.
3. Claude kendi hayal gücünü de kullanır.
4. Aramaya dayalı bütün usuller yasaktır. Usul bir denklem çeşidinin çözümüdür: diferansiyel, sistem, cebirsel veya başka; yaratıcılığa bırakılmıştır.
5. "Bu engel aşılamaz" demek yasaktır. Odak: problemin yeniden nasıl kurulacağı.

Döngü: mesaj gönder → cevabı oku → Lean veya sayımla sına → sonucu ve sorunları Gemini'ye bildir → tekrar.
Her turun kaydı `urun/lean_starlight/GEMINI_TUR_NN.txt` (Gemini cevabı) ve `GEMINI_DEFTER.md` (sınama sonucu).

## Kayıt: F 3-I 431
Arama ve yinelemeli usuller (dal-sınır, tamsayılı programlama, durum taraması, tembel kesim üretimi) teklif edilmez; hususî örneğe matuf yama ailesi yazılmaz. Çözüm bütün çiftler için tek denklem çeşididir. Tur 5-12'de yazılan aileler ve tembel döngü kusurlu işaretlidir; silinmemiştir.

## Kayıt: F 3-I 432
Çözüm, asıl sistemin (Durum, Komut, geçiş) elemanlarını bir dönüşümle çevirmekten çıkar; ayrı model kurulmaz. Laplace misaldir; dönüşüm bulunacaktır.

## Kayıt: padişahın yönlendirmesi (koordinat sistemi)
Yeni sohbet açılmaz; Starlight Arena sohbeti (https://gemini.google.com/app/c8596e9eaf6ad06a, "Starlight Arena Yarışması Analizi") kullanılır. Aramayla gelen her çözüm teklifi reddedilir. Aranan: işlem, hücre, sayı bölgelerinden kurulu, birbirine dik eksenli koordinat sistemi; resmi çizilir (dikliği sığdırmak için bagetler ve kürelerle), yalnız güzellik için değil, çözmeyi kolaylaştırmak için. Koordinat sistemi `koordinat/` dizinindedir.

## Kayıt: padişahın yönlendirmesi (açık kapı yasağı)
Gemini'ye "hangi parçanın açık kaldığını bildir" cümlesi yazılmaz; açık kapı bırakmak onu yeterince düşünmekten alıkoyar. Gemini'den eksiksiz kural istenir; bulana kadar bize dönmemesi, soru sormaması, kısmî sonuç sunmaması bildirilir; kuralın tutmadığı ilk örnekte düzeltip baştan yoklaması beklenir. Tur 32'de benim yazdığım "açık kalanı bildir" cümlesi bu kayıtla hükümsüzdür.

## Kayıt: F 3-I 433 (test izni) ve katlama fikri
- Test yasağı Claude'a aittir: padişah "test et" demedikçe Claude hiçbir şeyi test etmez, izin de istemez. Gemini'nin kendi testleri serbesttir ve Gemini'den test beklenir. Tur 37 cevabı gelirse Claude onu sınamaz, padişaha okunacak biçimde sunar.
- Padişahın verdiği "sayı doğrusu kendi üstüne katlanmış" fikri geliştirilecek matematiksel modeldir; aranan, katlamanın her başlangıç, hedef, sinir ve oda sayısı için tek ve aynı kuralla nasıl kurulacağıdır. Arama ve bütün ihtimalleri yığmak yasaktır.
