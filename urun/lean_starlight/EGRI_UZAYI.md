# Eğri Uzayı: Program Eğrisinin Koordinat Sistemi ve Kaideleri

Bu belge `egri_uzayi.html` dosyasının tarifidir. Dosya, bir programı (adımlar dizisini) üç boyutlu bir küpte tek bir eğri olarak çizer; oda ezmeyi, ara sayı paylaşımını, çıkarma ve bölme ile inişi hesaba katar.

## Sual 1: Eğri hangi eksenlerde çizilir?

Cevap: Üç eksende. **Adım** (zaman), **oda** ve **değer yüksekliği**. Değer yüksekliği üç kipte okunur: lineer (değer ÷ sınır), logaritma (ln değer ÷ ln sınır), çift logaritma (ln ln değer, 0 ile 1 arasına çekilmiş; değer 2'den küçükse sıfır).

Çift logaritmanın faydası şudur: bir kare alma adımı bu kipte eğimi ln 2 olan düz bir doğru çizer. Yani bölünmeden kare alarak yükselen bir program düz, yumuşak bir eğri olur; zikzak ancak gerçekten yön değiştiren adımda belirir.

## Sual 2: Bir adımda ulaşılabilecek değerin tavanı nedir?

Cevap: Işık konisidir. En büyük başlangıç değeri K0 olsun. Her adım sonrası tavan K(t+1) = en küçük(sınır, en büyük(K(t)², 2·K(t))).

İspat: Her işlemin sonucu, girdilerinin en büyüğü m için, en çok max(m², 2m)'dir. Toplama en çok 2m, çarpma en çok m², çıkarma ve bölme girdiyi küçültür. Tümevarımla t adım sonra hiçbir değer K(t)'yi aşamaz. Bir hedef h için alt sınır, K(t) ≥ h olan en küçük t'dir. Eğri bu koninin dışına çıkamaz; çıkıyorsa program kurala uymuyordur.

## Sual 3: Odalara yazma ve ezme hangi kaideyle olur?

Cevap: Her yeni sonuç, o adımdan sonra bir daha okunmayacak olan değerin odasına yazılır; hiç boş yahut ölmüş oda yoksa, en geç okunacak değerin odası ezilir (Belady kaidesi) ve bu, hata olarak yazılır. Böylece ezme ya "ömrü bitmiş değerin üstüne yazmak" olarak kurallıdır ya da "hâlâ lazım olanı kaybetmek" olarak hata sayılır.

## Sual 4: Paylaşım nasıl görülür?

Cevap: Birden çok adımda okunan ara sayı, noktasında kesikli halka alır. Halkalı nokta paylaşılan ara sayıdır.

## Sual 5: Çıkarma ve bölme zikzakı ne zaman kurallıdır?

Cevap: İnen adım (çıkarma, bölme) ancak hedefe giden yolda ise kurallıdır; hedefe gitmeyen inen adım kuralsızdır ve sayılır. Hedefe gitmeyen her adım ayrıca "ölü adım" olarak sayılır. Bilgi kutusu "inen adım: n (kurallı a, kuralsız b)" yazar.

## Sual 6: Eğrinin düzgünlüğü nasıl ölçülür?

Cevap: Son hedeften geriye, her adımda geç yaratılan ayakla bir omurga çıkarılır. Omurgada ln değer farkının işareti değişimi sayısı, **yön değişimi**dir. Sıfır ise eğri tek yönlü ve düzgündür; sıfırdan büyükse her değişim bir inen adımdır ve yukarıdaki kaideyle açıklanır.

## Sual 7: Bu sistem en kısa programı bulur mu?

Cevap: Hayır. Bu sistem verilen programı modeller, kurala karşı denetler, ışık konisiyle alt sınırı gösterir. En kısa programı üreten çözüm bu dosyada yoktur ve bu dosyanın iddiası da o değildir. Dosya tarayıcıda açılıp denenmemiştir.

## Kullanım

Dosyayı tarayıcıda aç. Sürükle: döndür. İki parmak: yakınlaştır. Noktaya dokun: nasıl doğduğunu, hangi odada olduğunu, kaç adımda kullanıldığını gör. "Program ve ayar" düğmesiyle sınır, oda sayısı, başlangıç, hedef ve program girilir.
