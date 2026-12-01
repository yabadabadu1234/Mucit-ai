import sys, re, json, html, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'turetme_motoru'))
import istikak

K = 'فلح'
D, H, X = '●', '◐', '○'

MANA = [
 dict(id='m1', ad='yarmak', sahne='Kuru, sert bir tarla. Çiftçi saban demirini batırıyor, toprak iki yana ayrılıyor, arkada uzun bir karık kalıyor. Sahnede yaran, yarılan, demir, tarla ve karık var.',
  fiil_ad='yarma', yapan='yaran', yapilan='yarılan şey', yer='yarılan yer', vasita='yarma aleti (saban demiri)', biçim='yarma biçimi | yarılmış pâre, yarık',
  tafdil='daha çok yaran, daha yarık', tasgir='küçük yarık', sifat='yarılmış, yarık', mubalaga='çok yaran', mensub='yarmaya ait', sinai='yarıklık, yarma hâli',
  cins='yarık türü, yarıklar takımı', cem='yarıklar, yarma işleri', mimi='yarma işi | yarma yeri'),
 dict(id='m2', ad='toprağı sürmek, çiftçilik', sahne='Aynı çiftçi mevsimlerce bunu yapıyor: sürüyor, tohum atıyor, bekliyor, biçiyor. İş bir meslek; geçim bundan; yeri tarla, aleti saban.',
  fiil_ad='toprağı sürüp ekme', yapan='çiftçi, ekinci', yapilan='sürülen toprak, ekilen tarla', yer='tarla', vasita='saban', biçim='sürme biçimi | karık (sürülmüş çizgi)',
  tafdil='daha iyi çiftçi, en çok süren', tasgir='küçük tarla, genç çiftçi', sifat='sürülmüş, ekilmiş', mubalaga='işi meslek edinmiş çiftçi', mensub='çiftçiliğe ait', sinai='çiftçilik',
  cins='çiftçi sınıfı, tarlalar', cem='çiftçiler, tarlalar', mimi='çiftçilik işi | ekim yeri'),
 dict(id='m3', ad='yarık hâli (yarık dudak, çatlak)', sahne='Yaz sonunda tarla kuruyor ve çatlıyor; kışın dudak çatlıyor. Kimse yarmadı, yarık orada duruyor. Sahnede iş yok, hâl var; bir de o hâli taşıyan toprak ya da dudak.',
  fiil_ad='yarık hâlinde bulunma', yapan='yarığı taşıyan (yarık dudaklı, çatlamış)', yapilan='—', yer='yarığın bulunduğu uzuv veya yüzey', vasita='yarığı doğuran sebep (kuruluk, sertlik)', biçim='çatlağın görünüşü',
  tafdil='daha yarık | yarık dudaklı (ayıp)', tasgir='küçük çatlak', sifat='yarığı olan, çatlak', mubalaga='çok çatlak', mensub='yarığa mensup', sinai='yarıklık',
  cins='çatlak türü', cem='çatlaklar', mimi='yarık hâli | yarığın yeri'),
 dict(id='m4', ad='kurtuluş, zafer, murâda erme', sahne='Önünde engel var: duvar, nehir, düşman. Biri yarığı bulup geçiyor ve öte yana varıyor. Kurtuluş bir iş değil, varılan bir hâl; özne kurtulan kişi.',
  fiil_ad='kurtuluşa erme', yapan='kurtulan, murâda eren', yapilan='kurtuluşa erdirilen', yer='kurtuluşa erilen yer (cennet)', vasita='kurtuluş vesilesi', biçim='kurtuluş hâli',
  tafdil='daha çok kurtulan', tasgir='küçük kurtuluş; özel ad (Fulayh)', sifat='kurtuluşa ermiş', mubalaga='çok kurtulan', mensub='kurtuluşa ait', sinai='kurtulmuşluk',
  cins='kurtulanlar topluluğu', cem='kurtulanlar, kurtuluşlar', mimi='kurtuluşa erme | kurtuluş yeri'),
 dict(id='m5', ad='bekâ, kalıcılık', sahne='Geçen yok olmadı, öte yanda duruyor, kalıyor. Bekâ bir hâl; sürüp gidiyor, bir yurdu ve bir sebebi var.',
  fiil_ad='kalıcılık', yapan='bâkî kalan', yapilan='bâkî kılınan', yer='bekâ yurdu', vasita='kalıcı kılan sebep', biçim='kalıcılık hâli',
  tafdil='daha kalıcı', tasgir='kısa süreli kalıcılık', sifat='bâkî', mubalaga='çok kalıcı', mensub='bekâya ait', sinai='bâkîlik',
  cins='bâkîler', cem='bekâlar', mimi='kalma işi | kalma yeri'),
 dict(id='m6', ad='sahûr (seher yemeği)', sahne='Oruçlu, şafaktan önce kalkıp yemeğini yiyor; orucun gücü ondan. Yemek bir iş, vakti seher, yenen şey sahur.',
  fiil_ad='seher yemeği yeme', yapan='sahur yiyen', yapilan='sahur olarak yenen yemek', yer='sahur vakti', vasita='sahur yemeği', biçim='sahurun yenişi',
  tafdil='daha çok sahur yiyen', tasgir='küçük sahur', sifat='sahurlu', mubalaga='çok sahur yiyen', mensub='sahura ait', sinai='sahurluk',
  cins='seher yemekleri', cem='sahurlar', mimi='sahur yeme | sahur vakti'),
 dict(id='m7', ad='hile (mekr)', sahne='Kamus: hile ile kazanır ya da hile ile kurtulur. Kapı kapalı, kurnazlıkla aşılıyor. Hileyi kuran, kandırılan ve bir araç var.',
  fiil_ad='hile yapma', yapan='hileci', yapilan='hileye uğrayan', yer='hile sahnesi', vasita='hile aracı', biçim='hilenin kuruluşu',
  tafdil='daha hilekâr', tasgir='küçük hile', sifat='hileli', mubalaga='çok hileci', mensub='hileye ait', sinai='hilekârlık',
  cins='hile türü', cem='hileler', mimi='hile yapma | hile yeri'),
 dict(id='m8', ad='bahş (pazarlıkta yapay artırma)', sahne='Kamus: pazarda satıcıyla danışıklı bir adam mala talip görünüyor, fiyatı yapay biçimde yükseltiyor; gerçek alıcı bu baskıyla yüksek fiyata razı oluyor. İş, yapan, mal ve pazar var.',
  fiil_ad='pazarlıkta yapay fiyat artırma', yapan='fiyatı şişiren danışıklı alıcı', yapilan='fiyatı şişirilen mal', yer='pazar yeri', vasita='yapay talep (danışıklı alıcı)', biçim='şişirme biçimi',
  tafdil='daha çok şişiren', tasgir='küçük artırma', sifat='şişirilmiş', mubalaga='çok şişiren', mensub='bahşa ait', sinai='bahşçılık',
  cins='bahş türü', cem='bahşlar', mimi='artırma işi | pazar yeri'),
]
NM = len(MANA)

# ---- BÂBLAR: (hüküm, fiil, gerekçe) -------------------------------------
BAB = {
'II': [
 (D,'iyice, çok yerde yarmak','Tarla geniş, toprak katıysa tek darbe yetmez; aynı işi yine yine, her yerine uygulayarak yararsın. II. bâb işi çoğaltmak ve her yerine yaymaktır; yarmak buna çok uygun.'),
 (D,'tarlayı baştan başa sürmek','Bütün tarlayı karış karış sürmek: işin kapsamı büyüdü. Çiftçi için gündelik bir sahne.'),
 (D,'çatlatmak, yarık hâline getirmek','II. bâb aynı zamanda bir şeyi bir hâle sokar. Yarık hâli kendiliğinden doğar ama bir sebep (kuruluk, soğuk, güneş) toprağı "çatlatan" olabilir; o zaman yarık, birinin yaptığı bir şey gibi anlatılır.'),
 (D,'kurtuluşa erdirmek, kurtarmak','Kurtuluş kendi başına olan bir hâl; ama biri başkasına yol açıp onu engelin öte yanına geçirebilir. II. bâb tam bu: hâli başkasına yaşatmak.'),
 (D,'bâkî kılmak','Birinin kalıcı olmasını sağlayan bir başkası düşünebiliriz ("onu bâkî kıldı"). Lâzım hâli geçişli kılma yine II. bâbın işi.'),
 (H,'sahura kaldırmak, sahur yedirmek','Ramazan gecesi kapı kapı dolaşıp herkesi sahura kaldıran düşün. Burada çoğaltma değil, başkasını işe sokma var; II. bâbın ikinci vazifesi. Yine de bu bâb sahura özgü bir şey anlatmıyor, bu yüzden dolaylı.'),
 (D,'hileyi çoğaltmak, iyiden iyiye hile yapmak','Hile tek hamleyle bitmez; oyun üstüne oyun kurulur. Yoğunlaştırma burada gayet yerinde.'),
 (D,'fiyatı iyice şişirmek','Danışıklı adam fiyatı adım adım yukarı çeker: her bağırışta biraz daha. Bu işin doğası zaten çoğaltmadır.')],
'III': [
 (D,'iki taraftan yarıp ortada buluşmak | birbirini yarıp koparmak | karşılıklı kesişip bölüşmek','Yarma karşılıklı yapılabilir: bir dağın iki yanından tünel açan iki ekip, ortada buluşur. İki taraf birbirine karşı da yarabilir: aralarındaki bağı yarıp koparırlar. Ya da bir malı ortadan yarıp ikisi de payını alır. Üç ayrı sahne, hepsi mufâ\'alenin karşı karşıya oluşuna oturuyor.'),
 (D,'aynı tarlayı iki uçtan sürüp birleşmek','İki çiftçi aynı tarlayı iki uçtan sürer, ortada karık karığa kavuşur; ya da kim önce biter diye yarışırlar. Karşılıklılık tam tutuyor.'),
 (H,'iki yarığın birbirine doğru ilerleyip birleşmesi','Kurumuş tarlada iki çatlak birbirine doğru ilerler ve birleşir; dışarıdan bakınca karşılıklı iş gibi. Ama çatlağın niyeti yok: biri öbürüne "karşı" hamle yapmıyor.'),
 (D,'kurtuluşta yarışmak | birbirini kurtarmak','Kur\'ân\'da sihirbazlar şöyle der: "bugün üstün gelen felâh bulmuştur" (20:64). Yani kurtuluş bir yarışa dönmüş, iki taraf var, biri öbürünü geçiyor. İki kişi birbirini de kurtarabilir; iki sahne de tutuyor.'),
 (H,'birbirinin kalıcılığına çalışmak','İki kişi birbirinin ayakta kalmasına çalışabilir. Ama bekâ bir hâl; karşılıklılık ancak çabayı anlatır, bekânın kendisini değil.'),
 (D,'birlikte sahur yemek','Aile aynı sofrada kalkıp birlikte yer; birlikte yapmak mufâ\'alenin tam işi.'),
 (D,'karşılıklı hile yapmak','İki hilekâr birbirini kandırmaya çalışır; oyun karşılıklı.'),
 (D,'karşılıklı fiyat pazarlığı yapmak','Pazarlık zaten iki tarafın işidir; alıcı aşağı çeker, satıcı yukarı çeker.')],
'IV': [
 (H,'yarık hâle girmek | yarma işini yaptırmak','IV. bâb bir hâle girmek ya da girdirmektir. Toprak yarılmış hâle girer; ya da çiftçi başkasına yarma işini yaptırır. Yarma bir iş olduğundan bu bâb işin kendisinden çok sonucuna girişi anlatır.'),
 (H,'ekim mevsimine girmek','Mevsim gelince "ekime girilir": bir zamana girmek IV. bâbın bir işi. Ama sürüp ekmenin kendisi bu bâbla anlatılmaz.'),
 (D,'yarık hâline girmek','Toprak kurur ve bir sabah yarık hâline girmiştir. Dışarıdan iş yok; bir hâle giriş var. Bu, IV. bâbın en açık işi.'),
 (D,'kurtuluş hâline girmek | kurtuluşa erdirmek','Engeli aşan kurtuluş hâline girer. Kur\'ân bu kökü kırk yerde yalnız bu bâbla söyler; yani yarıktan geçip öte yana varışı "girmek" olarak düşünür. Aynı bâb başkasını kurtuluşa erdirmeyi de taşır.'),
 (D,'bâkî hâle girmek | bâkî kılmak','Öte yana geçen kalıcı hâle girer; ya da biri bir şeyi kalıcı kılar. Hâle girmek bekâda tam yerinde.'),
 (D,'seher vaktine girmek','"Sabaha girdi" gibi bir zamana girmek de IV. bâbın işi. Seher vaktine girmek sahur sahnesinin başlangıcıdır.'),
 (H,'hileli hâle girmek','Hileye girişmek bir iştir, hâl değil. Bu bâb ancak "hilekâr bir tavra girmek" gibi dolaylı bir şey söyler.'),
 (H,'artırma hâline girmek','Pazarlığın artırma safhasına girmek mümkün, ama bahş danışıklı bir hamledir, bir hâl değil.')],
'V': [
 (D,'yavaş yavaş yarılmak, yarıla yarıla açılmak','Dağ başında kuru bir taş, günlerce ısınıp soğuyunca yavaş yavaş açılır. V. bâb işin kademe kademe olmasını ve ağırdan ağıra ilerlemesini anlatır. Şakk kökü Kur\'ân\'da bu bâbla üç yerde geçer; yani yarma ailesi bu manaya gerçekten gidiyor.'),
 (H,'çiftçiliğe soyunmak','V. bâb bir işe kendini vermeyi de anlatır: çiftçiliğe soyunmak. Mümkün ama sürmenin özünde böyle bir "soyunma" yok.'),
 (D,'yarıla yarıla açılmak (çatlağın büyümesi)','Çatlak her gün biraz daha açılır, bir gecede değil. Zamana yayılan oluş V. bâbın işi.'),
 (H,'kurtuluşa çabalamak, kurtulmuş gibi görünmek','Kurtuluş bir hâl. Ona doğru çaba gösteren ya da kurtulmuş gibi duran düşünülebilir, ama kurtuluşun kendisi bu bâbla söylenmez.'),
 (H,'kalıcı olmaya çalışmak','Bekâ için gayret edilir, ama bekâ gayretle gelmez; çabayı anlatır, hâli değil.'),
 (D,'sahura hazırlanmak, kendini sahura vermek','Gecenin sonunda kalkıp yavaş yavaş sofrayı hazırlayan: kademe ve hazırlık. Sahurun doğası buna çok uygun.'),
 (D,'hileye başvurmak, kendini hileye vermek','Hileye başvurmak bir seçimdir, çabayla yapılır; V. bâb bu kendini işe veriş vazifesine uyuyor.'),
 (H,'fiyatı yavaş yavaş şişirmek','Kademe vazifesi tutar, ama bahş çoğu kez bir andaki danışıklı hamle; yavaşlık onun özü değil.')],
'VI': [
 (H,'birbirini yarmak | yarılmış gibi görünmek','VI. bâb karşılıklılık ya da yapar görünmedir. İki taraf birbirini yarabilir ama "karşılıklı tünel" sahnesini III. bâb zaten anlatıyor; VI. bâb burada daha çok "yarılmış gibi görünmek" yönünde kalır.'),
 (H,'sürmede karşılıklı yarışmak','İki çiftçi sürme yarışına çıkar. Bu da mümkün ama yarış sahnesi III. bâbın işi.'),
 (H,'yarığı varmış gibi görünmek','Birinin yarık dudaklı gibi görünmesi (taklit) mümkün ama bunu yapan kimseyi bu sahnede kolay düşünemiyoruz.'),
 (D,'kendini kurtulmuş göstermek | birbirine kurtuluş dilemek','Bir kimse kurtulmuş gibi davranabilir; iki kişi birbirine kurtuluş diler. İki iş de VI. bâbın vazifesi.'),
 (H,'birbirinin bekâsını dilemek','Karşılıklı dua olabilir ama bekâ dilemek zorlama.'),
 (D,'karşılıklı sahur yemek, birbirini sahura çağırmak','Komşular birbirini sahura çağırır; karşılıklılık sahurun gündelik bir sahnesi.'),
 (D,'birbirini hileyle aldatmak','İki taraf birbirini aldatır: karşılıklı hile.'),
 (D,'birbirinin fiyatını şişirmek','İki danışıklı taraf birbirinin fiyatını yükseltir.')],
'VII': [
 (D,'kendiliğinden yarılmak','Kuruyan toprak kimse dokunmadan yarılır. VII. bâb tam bunu anlatır: işin kendiliğinden olması.'),
 (H,'sürülmeye elverişli hâle gelmek','Yağmurdan sonra toprak yumuşar ve sürülür hâle gelir: sürme bilinçli iş, ama "sürülüverir" hâli VII. bâbla söylenebilir.'),
 (D,'çatlağın kendiliğinden belirmesi','Çatlak hiçbir işin sonucu değil, bir oluş. VII. bâb bu oluşu tam karşılar.'),
 (H,'kendiliğinden kurtuluş hâline girmek','Dışarıdan hiçbir iş olmadan kurtulmak ancak mucize gibi gelir; sahnede böyle bir an kolay kurulmuyor.'),
 (H,'kendiliğinden kalıcı olmak','Bekâ kendiliğinden olabilir, ama sebepsiz olmaz.'),
 (X,'—','Sahur yemek bir irade işidir: kimse kendiliğinden sofraya oturup yemek yemez. Kendiliğinden sahur sahnesi yok.'),
 (X,'—','Hile kasıt ister. Kendiliğinden hile olmaz, olursa hile olmaz.'),
 (X,'—','Danışıklı fiyat şişirme düşünülmüş bir hamledir; kendiliğinden olsa artık bahş olmaz, piyasa hareketi olur.')],
'VIII': [
 (D,'kendi payına yarıp almak','Bir kumaşı ortadan yarıp kendi payını ayıran: VIII. bâb işin kendi lehine yapılmasını anlatır.'),
 (D,'kendi tarlasını sürmek, kendi hesabına ekmek','Başkasının değil kendi tarlasını sürmek: kendi lehine yapma.'),
 (H,'kendini çatlatmak','Kendi eliyle çatlak açmak mümkündür ama tuhaf bir sahne; kimse kendi dudağını yarmaz.'),
 (D,'kendi için kurtuluşu elde etmek','Birinin kendi adına kurtuluş kazanması gayet yerinde.'),
 (H,'kendine kalıcılık kazandırmak','Kendi bekâsını sağlamak mümkün ama dolaylı kuruluyor.'),
 (D,'kendine seher yemeği hazırlamak','Kendi hesabına sahur sofrası hazırlamak: kendi lehine yapma.'),
 (D,'kendi çıkarına hile yapmak','Hile zaten kendi çıkar için yapılır; VIII. bâb bunu açıkça söyler.'),
 (D,'kendi lehine fiyatı şişirmek','Danışıklı adam kendi tarafı için fiyatı şişirir.')],
'IX': [
 (X,'—','IX. bâb bir ayıp ya da renk hâline girmeyi anlatır (kızarmak, sararmak). Yarma bir iş; kendi başına renk ya da ayıp hâli değil.'),
 (X,'—','Sürmek bir iştir; ayıp veya renk hâline girmek değil.'),
 (D,'yarık dudaklı hâlini almak','Yarık bir ayıp hâlidir; ayıp hâline girmenin tam sahnesi.'),
 (X,'—','Kurtuluş ne bir ayıp ne bir renk; hâle girişi başka bâblar anlatır.'),
 (X,'—','Bekâ ayıp ya da renk hâli değil.'),
 (X,'—','Sahur bir yemek; ayıp ya da renk hâli değil.'),
 (H,'hileci hâlini almak','Hilekârlık huy olarak bir ayıp sayılabilir ve birinin bu hâle girmesi düşünülebilir; ama bu eylemi değil huyu anlatır.'),
 (X,'—','Fiyat şişirme bir hamledir, ayıp ya da renk hâli değil.')],
'X': [
 (D,'yarılmasını istemek','Bir şeyin yarılmasını istemek: X. bâb talebi anlatır; sahne basit.'),
 (D,'toprağın sürülmesini istemek','Çiftçilikten yardım istemek ya da toprağın sürülmesini talep etmek.'),
 (H,'bir şeyi yarık bulmak, yarık saymak','X. bâbın ikinci işi bir şeyi öyle bulmak ya da saymaktır; yarık hâli istenmez ama bir şey yarık bulunabilir.'),
 (D,'kurtuluş dilemek','Kurtuluş istemek: Mekâyîs "isteflihî bi-emriki" der, "kendi işine bak, kurtuluşunu ara". Talep sahnesi tam.'),
 (D,'kalıcılık dilemek','Bekâ istemek: yaygın bir dilek.'),
 (D,'sahur istemek','Çocuk ya da yaşlı sahur yemeği ister; talep tutuyor.'),
 (H,'hileyi uygun görmek','Bir kimse hileyi uygun bulabilir ("bunu hile yapsak"); talep dolaylı.'),
 (H,'artırmayı istemek','Danışıklı adamdan fiyat yükseltmesini istemek mümkün ama gizli bir iş; açıkça talep edilmez.')],
'XI': [(H,'iyiden iyiye yarık hâline girmek','XI. bâb IX. bâbın şiddet hâlidir: tam yarık dudaklı kesilmek. Yarık ayıp olduğu için şiddeti düşünülebilir.')]+[(X,'—','XI. bâb ayıp ve renk hâlinin şiddetini anlatır; bu mana ayıp ya da renk hâli değil.')]*7,
'XII': [(H,'iyiden iyiye yarık hâline girmek (şiddetli)','XII. bâb de ayıp hâlinin şiddet derecesidir; yarık hâline uyar ama yeni mana katmaz.')]+[(X,'—','XII. bâb ayıp ve renk hâlinin şiddetini anlatır; bu mana ayıp ya da renk hâli değil.')]*7,
'XIII': [(H,'iyiden iyiye yarık hâline girmek (azamî şiddet)','XIII. bâb ayıp hâlinin en üst şiddetidir; yarık hâline uyar ama yeni mana katmaz.')]+[(X,'—','XIII. bâb ayıp ve renk hâlinin şiddetini anlatır; bu mana ayıp ya da renk hâli değil.')]*7,
}
LAZIM = {'V','VI','VII','IX','XI','XII','XIII'}

# ---- SÜLÂSÎ VE ÖTEKİ VAZİFELER: (hüküm, okuma, gerekçe) × 8 mana --------------
G = {
'fail': [
 (D,'yaran','Saban demirini toprağa batıran el var; işi yapana ad verirsin: yaran.'),
 (D,'çiftçi, ekinci','Tarlayı sürüp tohum atan kişi. Fellâh aynı kişiyi meslek olarak adlandırır; fâil ise o anda işin başındaki hâlini gösterir.'),
 (D,'yarık hâlinde bulunan','Yarık bir iş değil hâldir; ama hâlin de taşıyıcısı olur: çatlamış toprak, çatlamış dudak. Fâil kalıbı "sâkin", "bâkî" gibi hâl taşıyıcılarına da verilir.'),
 (D,'kurtulan','Engeli aşıp öte yana varan kişi: kurtulan. Kurtuluşun öznesi doğrudan fâil; Kur\'ân\'daki müflih de budur.'),
 (D,'bâkî kalan','Geçip de yok olmayan, kalan. "Bâkî" kelimesi zaten bir fâildir.'),
 (D,'sahur yiyen','Şafaktan önce kalkıp yemek yiyen oruçlu. Eylem de yapan da belli.'),
 (D,'hileci','Hileyi kuran, kandıran kişi. Yapan belli, mağdur ayrı biri.'),
 (D,'fiyatı şişiren danışıklı alıcı','Pazarda danışıklı biçimde fiyatı yükselten adam. Yapan belli, gerçek alıcıdan ayrı bir rol.')],
'meful': [
 (D,'yarılan şey','Yarma işinin üzerine geçtiği nesne: karık, yarılan toprak.'),
 (D,'sürülen toprak','Sürme işinin üzerinde yapıldığı toprak: sürülen tarla.'),
 (X,'—','Yarık bir hâldir; bir şeye yapılan bir iş değil. Kimse bir şeye "yarık yapmıyor" ki "yarık yapılan" çıksın; hâlin taşıyıcısı fâil tarafında kalır.'),
 (X,'—','Sülâsî kalıpta kurtuluş kendi başına olan bir şey: "kurtuluşa eren" vardır ama "kurtuluşa erdirilen" yoktur. Ona nesne bağlamak için işi başkasına yüklemek gerekir; bu IV. bâbın işi.'),
 (X,'—','Bekâ da böyle: kalan vardır, bâkî kılınan ancak başkası kıldığında doğar (II. ya da IV. bâb). Sülâsî kalıp işin üzerine geçeceği bir nesne vermez.'),
 (D,'yenen sahur','Yeme işinin üzerine geçtiği şey: sahur yemeği.'),
 (D,'hileye uğrayan','Hilenin üzerine geçtiği mağdur.'),
 (D,'fiyatı şişirilen mal','Danışıklı hamlenin üzerine geçtiği şey: fiyatı yükselen mal.')],
'mekan': [
 (D,'yarılan yer','Saban demirinin yarıp geçtiği yer: tarla, kaya. "Yarma yeri" diye bir yer var.'),
 (D,'tarla','Sürülüp ekilen yer; çiftçilik işinin yeri belli.'),
 (D,'yarığın bulunduğu yer','Dudağın ortası, toprağın şu parçası: hâl bir yerde durur, o yere ad verirsin.'),
 (D,'kurtuluşa erilen yer','Engelin öte yanı, sığınak, cennet. Cebel, Lisân\'dan şunu aktarır: cennet ehline müflihûn denmesi ebedî bekâya kavuştukları içindir; yani kurtuluşa bir yurt düşünülmüş.'),
 (D,'bekâ yurdu','Kalıcı olunan yer ("dâr-ı bekâ"). Kalmak bir yerde olur.'),
 (D,'sahur vakti','Şafaktan önceki saatler. Mekân/zaman kalıbı vakti de gösterir; sahur zamana en çok bağlı yemektir.'),
 (H,'hile sahnesi','Hile bir sahnede kurulur ama yer hileye ayrı bir mana katmaz; kimin kime yaptığı yerden önemli.'),
 (D,'pazar yeri','Danışıklı artırma ancak bir pazarda ya da artırma salonunda olur.')],
'alet': [
 (D,'yarma aleti (saban demiri)','Yaran şey bir vasıtadır. "Demir demirle yarılır" atasözü (Mekâyîs, Kamus, Zemahşerî) bunu söylüyor: yaran, demirdir.'),
 (D,'saban','Sürmenin vasıtası; sürüp ekmeyi bir aletle yaparsın.'),
 (H,'yarığı doğuran sebep','Yarığı oluşturan şey (kuruluk, soğuk) bir alet değil bir sebep; elin tuttuğu bir şey değil, hâli doğuran. Sebebe alet demek yarım doğru.'),
 (D,'kurtuluşun anahtarı, vesilesi','Kurtuluşu açan şey: bir anahtar gibi. Yarıktan geçmek için bir yol gerekir; bu, yarma aletinin mecâzî devamı.'),
 (D,'kalıcı kılan vasıta','Bekâyı sağlayan şey: sahur orucun gücünü böyle taşır. Bir vasıta söz konusu.'),
 (H,'sahur sofrası, kabı','Sahurda kap ve sofra araç olur ama sahuru sahur yapan o değil, vakit ve niyet; alet ikincil.'),
 (D,'hile aracı','Sahte belge, tuzak, yalan: hile bir vasıtayla kurulur.'),
 (H,'yapay talep (danışıklı kişi)','Yapay talebi taşıyan danışıklı adam bir araç gibi kullanılır; ama kişi olduğu için aletten çok fâile benzer.')],
'merre': [
 (D,'bir defalık yarma','Saban demirinin bir kez inip kalkması: bir darbe, bir yarış.'),
 (D,'bir defalık sürüm','Tarlayı bir kez sürmek: bir sürüm. Mevsimde iki üç sürüm yapılır, her biri sayılabilir.'),
 (H,'çatlağın bir anda belirişi','Bir sabah bakarsın, çatlamış. Hâl sürer ama başlangıcı bir andır; merre yalnız o anı yakalar.'),
 (D,'bir defalık kurtuluş','Kurtuluş bir defadır: engeli aşıp öte yana geçtiğin an. Bir defalık kurtuluş tam yerinde.'),
 (X,'—','Bekâ süreklidir; "bir defa bâkî kalmak" kelimenin kendi manasıyla çelişir. Bir defalık kalıcılık olmaz.'),
 (D,'bir öğün sahur','Bir gecenin sahuru: sayılabilir.'),
 (D,'bir hile','Tek bir oyun; sayılır.'),
 (D,'bir artırma hamlesi','Danışıklı adamın bir kez fiyat bağırması.')],
'heyet': [
 (D,'yarma biçimi | yarılmış pâre, yarık','Yarmanın iki yüzü var: nasıl yarıldığı (derin, ince, eğri) ve geriye kalan yarık. Hey\'et kalıbı ikisini de verir.'),
 (D,'sürme biçimi | karık','Nasıl sürüldüğü (derin, sığ, çapraz) ve tarlada kalan karık: iki mana.'),
 (D,'çatlağın görünüşü','Çatlak ince mi, yıldız gibi mi, uzun mu: hâlin bir görünüşü olur.'),
 (H,'kurtuluşun hâli','Kurtuluşun biçimi, ancak hâlin tarzı olarak anlaşılır; ayırt edici mana az.'),
 (H,'kalıcılığın hâli','Nasıl kaldığı; sürekli bir hâlin ayrı bir biçimi anlamlı bir şey söylemez.'),
 (H,'sahurun yenişi','Aceleyle mi, bol mu? Mümkün ama sahuru ayırt eden bir biçim yok.'),
 (D,'hilenin kuruluş tarzı','Nasıl kandırıldığı: sahte belge mi, yalan mı. Hile biçimleriyle ayırt edilir.'),
 (D,'şişirme biçimi','Kimin hangi sırayla bağırdığı: bahşın tarzları vardır.')],
'tafdil': [
 (D,'daha çok yaran, daha yarık','Yarma derecesi: en derin yaran, en çok yarılmış.'),
 (D,'en usta çiftçi','Çiftçiliğin derecesi: daha usta.'),
 (D,'daha yarık | yarık dudaklı','İki mana çıkar. "Daha yarık" derece. Ayrıca kusurlu uzuv adları bu kalıba girer: yarık dudak eksik bir uzuvdur, yani ayıp; bu yüzden aynı kalıp "yarık dudaklı"yı da verir.'),
 (D,'daha çok kurtulan','Kurtuluşun derecesi var: daha tam, daha geniş kurtuluş.'),
 (D,'daha kalıcı','Kalıcılığın derecesi: daha uzun süren. Süre ölçülebilir.'),
 (H,'daha çok sahur yiyen','Sahurda derece kurulur (daha bol), ama bu sahuru anlamlı biçimde derecelendiren bir ölçü değil.'),
 (D,'daha hilekâr','Hilede derece: daha kurnaz, daha tuzaklı.'),
 (D,'daha çok şişiren','Şişirmede derece: daha çok yükselten. Ölçülür.')],
'tasgir': [
 (D,'küçük yarık','İnce çatlak; küçültme ve nazlanma.'),
 (D,'küçük tarla, genç çiftçi','Küçük tarla ya da yeni başlayan çiftçi.'),
 (D,'ince çatlak','Kıl gibi çatlak.'),
 (H,'küçük kurtuluş; özel ad','Kurtuluşun küçültmesi ya sevgi ("kurtuluşçuk") ya özel ad olur; Kamus\'ta Fulayh adı geçer. Anlamı tam açık değil.'),
 (H,'kısa süreli kalıcılık','Kalıcılığı küçültmek onu bitirmek gibi: "kısa süreli kalıcılık" kendi kendini bozar. Ancak sevgi ya da özel ad olarak anlam kazanır.'),
 (D,'küçük sahur','Bir lokma, hafif seher yemeği.'),
 (D,'küçük hile','Oyuncuk hile.'),
 (D,'küçük artırma','Tek kuruşluk fiyat oyunu.')],
'mimi': [
 (D,'yarma işi | yarma yeri','Mîmî masdar eylemin adını ve yerini birlikte verir: yarmanın işi ve yeri.'),
 (D,'ekim işi | ekim yeri','Ekimin işi ve yeri.'),
 (H,'yarık hâli | yarığın yeri','Yarığın "işi" yok; yer kısmı var, eylem adı kısmı zorlama.'),
 (H,'kurtuluşa erme | kurtuluş yeri','Kurtuluş iş değil hâl; yer kısmı var, eylem kısmı dolaylı.'),
 (H,'kalma | bekâ yurdu','Bekâ iş değil; yer kısmı var, iş kısmı yok.'),
 (D,'sahur yeme | sahur vakti','Hem yeme işi hem vakti net.'),
 (D,'hile yapma | hile yeri','Hem iş hem yer anlaşılıyor.'),
 (D,'artırma işi | pazar','Hem iş hem pazar yeri.')],
'sifat': [
 (D,'yarılmış, yarık','Yarmadan sonra nesnede kalan kalıcı vasıf: yarık. Yarılan şeyin değişmez bir özelliği olur.'),
 (H,'sürülmüş, ekilmiş','Sürülmüş tarla geçici bir hâl; mevsim değişince ekilir. Vasıf var ama kalıcılığı sınırlı.'),
 (D,'yarığı olan, çatlak','Sıfat-ı müşebbehenin tam işi: nesnenin kalıcı bir özelliği.'),
 (D,'kurtuluşa ermiş','Kurtulanın sürekli vasfı.'),
 (D,'bâkî','Kalıcı olmak zaten bir vasıf.'),
 (X,'—','Sahur yemek bir eylem; yiyenin üzerinde kalıcı bir özellik bırakmaz. "Sahurlu" gece biter.'),
 (H,'hileli, hilekâr','Hile huy hâline gelebilir; ama bu eylemden değil huydan çıkar.'),
 (H,'şişirilmiş','Şişirilmiş fiyat bir anlık durum; kalıcı vasıf olamaz ama işlemin sonucunda kalır.')],
'mubalaga': [
 (D,'çok yaran','Çok ve sürekli yaran: işçi, kazıcı.'),
 (D,'işi meslek edinmiş çiftçi (fellâh)','Yarmayı geçim edinen, mevsimler boyunca aynı işi yapan. Mübalağa kalıbı bu "işi meslek edinen"i verir.'),
 (H,'çok çatlak','İş yapan yok; "çok çatlak" ancak derece olarak anlaşılır.'),
 (H,'çok kurtulan','Bir kez kurtulmak yetmez; defalarca felâh bulan düşünülebilir ama zorlama.'),
 (X,'—','Bekâda iş yok; "çok bâkî kalmak" iş değil derece; mübalağa iş yoğunluğunu anlatır.'),
 (H,'çok sahur yiyen','Sahur yılda bir ay; meslek olmaz, yoğunluk bildirmez.'),
 (D,'çok hileci','Hile alışkanlığı: tam yerinde.'),
 (D,'çok şişiren','Pazarın danışıklı adamı: bu iş bir meslek.')],
'mensub': [
 (D,'yarmaya ait','Yarmayla ilgili alet ve iş ("yarmaya mensup"). Nisbet her isme gelir; bu manada hiçbir sahne çelişmez.'),
 (D,'çiftçiliğe ait','Çiftçilikle ilgili: günlük dilde zaten "fellâh"tan nisbet kurulur (fellâhî).'),
 (D,'yarığa ait','Yarıkla ilgili.'),
 (D,'kurtuluşa ait','Kurtuluşla ilgili ("felâhî").'),
 (D,'bekâya ait','Bekâyla ilgili.'),
 (D,'sahura ait','Sahurla ilgili.'),
 (D,'hileye ait','Hileyle ilgili ("mekrî").'),
 (D,'bahşa ait','Bahşla ilgili.')],
'sinai': [
 (H,'yarıklık','Yarmanın soyut adı zaten "yarma"dır; "yarıklık" yarığın hâline gider, yarmayı değil.'),
 (D,'çiftçilik','Çiftçi olma hâli, çiftçi gibi yaşama: filâhatın soyut karşılığı.'),
 (D,'yarıklık','Hâlin soyut adı; kusurun adı.'),
 (D,'kurtulmuşluk','Kurtulmuş olma hâli.'),
 (D,'bâkîlik','Kalıcı olma hâli.'),
 (H,'sahurluk','Sahurun kendisi yeterli ad; soyut ikinci bir mana çıkmıyor.'),
 (D,'hilekârlık','Huy olarak soyutlanır; çok yerinde.'),
 (H,'bahşçılık','Bahş yapanın niteliği olarak kurulur; mana bahş yapana bağlı.')],
'ismasdar': [
 (D,'yarık, karık (yarma işinin ürünü)','Bir işin iki adı olur: işin kendisi ve işin bıraktığı şey. Masdar işi adlandırır; fiilin harflerinden eksik olan ism-i masdar işin ardından kalanı. Burada kalan yarık.'),
 (D,'ekin, mahsul','Ekimin ürünü: işten ürüne geçiş.'),
 (H,'yarık hâli','Yarık zaten ürünün kendisi; ikinci bir ürün yok, aynı mana tekrar ediliyor.'),
 (D,'selâmet, rahat (kurtuluşun ürünü)','Kurtuluşun ardında kalan nimet.'),
 (D,'bakiye, kalıntı','Bekânın ürünü: geride kalan.'),
 (D,'sahur yemeği','Mekâyîs\'in "felâh = sahur yemeği" dediği tam budur: eylemin adından çıkıp yemeğin kendisine geçiş.'),
 (D,'aldatılmış durum, kazanç','Hilenin ürünü.'),
 (D,'şişirilmiş fiyat','Bahşın ürünü.')],
'ismcins': [
 (D,'yarık türü, yarıklar takımı','Yarıkların toplu adı.'),
 (D,'çiftçi sınıfı, ekili tarlalar','Çiftçilerin ya da tarlaların topluluğu.'),
 (D,'çatlaklar topluluğu','Çatlakların toplu adı.'),
 (H,'kurtulanlar topluluğu','Kurtuluş sayılan bir şey değil; ancak kurtulanlar cemaati olarak toplu ad olur.'),
 (H,'bâkîler','Bâkîler topluluğu: zorlama.'),
 (D,'seher yemekleri türü','Sahur yemeklerinin cinsi.'),
 (D,'hile türü','Hile çeşitleri.'),
 (D,'bahş türü','Bahş çeşitleri.')],
'cem': [
 (D,'yarıklar, yarma işleri','Yarıkların çokluğu.'),
 (D,'çiftçiler, tarlalar','Çiftçiler ya da tarlalar.'),
 (D,'çatlaklar','Çatlakların çokluğu.'),
 (H,'kurtuluşlar','Her kurtuluş ayrı bir olay sayılırsa çoğul kurulur; mana az.'),
 (H,'bekâlar','Kalıcılık sayılmaz; ancak ayrı ayrı kalıcılıklar olarak.'),
 (D,'sahurlar','Ramazanın her günü bir sahur; çokluk tam yerinde.'),
 (D,'hileler','Hilelerin çokluğu.'),
 (D,'bahşlar','Bahş hamlelerinin çokluğu.')],
'masdar_I': [
 (D,'yarma','Saban demirinin toprağı yarışı; masdar bu işi bir ad olarak tutar.'),
 (D,'toprağı sürüp ekme','Sürüp ekme işinin adı.'),
 (D,'yarık hâlinde bulunma','Hâlin adı: yarıklık.'),
 (D,'kurtuluşa erme','Erilen hâlin adı: kurtuluş (felâh).'),
 (D,'kalıcılık','Bekâ: kalma hâlinin adı.'),
 (D,'seher yemeği yeme','Sahur yeme işinin adı.'),
 (D,'hile yapma','Mekr: hile yapma işi.'),
 (D,'pazarlıkta yapay fiyat artırma','Bahş: bu işin adı.')],
}
def kind_of(g):
    m = re.search(r'bâb ([IVX]+)', g)
    bab = m.group(1) if m else None
    if g.startswith('masdar · bâb'): return 'masdar_bab', bab
    if g.startswith('ism-i merre · bâb'): return 'merre_bab', bab
    if g.startswith('ism-i fâil · bâb'): return 'fail_bab', bab
    if g.startswith('ism-i mef') and 'bâb' in g: return 'meful_bab', bab
    if g.startswith('mekân/zaman/masdar-ı mîmî · bâb'): return 'mekan_bab', bab
    t = [('masdar · sülâsî','masdar_I'),('ism-i fâil · sülâsî','fail'),('ism-i mef','meful'),('mekân/zaman · sülâsî','mekan'),('âlet','alet'),
         ('tafdîl','tafdil'),('tasğîr','tasgir'),('masdar-ı mîmî · sülâsî','mimi'),('ism-i merre · sülâsî','merre'),('ism-i hey','heyet'),
         ('sıfat','sifat'),('mübalağa','mubalaga'),('mensûb','mensub'),('masdar-ı sınâî','sinai'),('ism-i masdar','ismasdar'),('ism-i cins','ismcins'),('cem','cem')]
    for k,v in t:
        if g.startswith(k): return v, None
    raise SystemExit('bilinmeyen: '+g)

def fiil_an(p):
    return re.sub(r'mak\b','an',re.sub(r'mek\b','en',p))

def cell_for(g, mi):
    kind, bab = kind_of(g)
    if bab:
        v, fiil, why = BAB[bab][mi]
        first = fiil.split(' | ')
        if kind == 'masdar_bab':
            rd = fiil
        elif kind == 'merre_bab':
            rd = ' | '.join('bir defalık: '+f for f in first)
        elif kind == 'fail_bab':
            rd = ' | '.join(fiil_an(f) for f in first)
        elif kind == 'meful_bab':
            if bab in LAZIM:
                return (X,'—','Bu bâbın işi kendi üzerine döner: yapılan da yapan da aynı kişi ya da şey; işin üzerine geçtiği ayrı bir nesne olmuyor. '+why)
            rd = ' | '.join('şu işe uğrayan: '+f for f in first)
        elif kind == 'mekan_bab':
            rd = ' | '.join('yeri veya vakti: '+f for f in first)
            if bab in LAZIM and v == D:
                v = H; why += ' Bu bâb kendi üzerine dönen bir iş anlattığı için yer, ancak "şurada" diye eklenirse kurulur.'
        if v == X: rd = '—'
        return (v, rd, why)
    return G[kind][mi]

def variant_cell(g, ad, mi, base):
    v, rd, why = base
    kind, _ = kind_of(g)
    mod = None
    if 'tesniye' in ad: mod = 'ikili'
    elif 'müennes' in ad: mod = 'müennes'
    elif 'cem' in ad: mod = 'çoğul'
    if not mod or kind in ('masdar_I','masdar_bab','merre_bab'): return base
    sy = ['T','T','T','P','P','T','T','T'][mi]
    if v == X: return base
    nv = v
    if sy == 'P' and v == D:
        nv = H
        why = why + ' (' + {'ikili':'İkili','müennes':'Dişil','çoğul':'Çoğul'}[mod] + ' biçim) Bu mana saydığımız bir şey değil bir hâl; ikili, dişil ya da çoğul ancak ayrı ayrı olaylar varsa kurulur.'
    return (nv, rd, why)

s, rows, red = istikak.tablo(K)
groups = collections.OrderedDict()
for r in rows:
    groups.setdefault(r['grup'], []).append(r)

cnt = [collections.Counter() for _ in range(NM)]
multi = [0]*NM
out = []
for g, rs in groups.items():
    gcells = [cell_for(g, mi) for mi in range(NM)]
    members = []
    for r in rs:
        cs = [variant_cell(g, r['ad'], mi, gcells[mi]) for mi in range(NM)]
        for mi,c in enumerate(cs): cnt[mi][c[0]] += 1
        members.append((r, cs))
    for mi,c in enumerate(gcells):
        if c[0] != X and ' | ' in c[1]: multi[mi] += 1
    out.append((g, gcells, members))

E = html.escape
cls = {D:'d', H:'h', X:'x'}
css = """
:root{--bg:#fbfaf6;--fg:#1d1b16;--mu:#6b655a;--bd:#d9d3c4;--d:#2c7a46;--h:#b7791f;--x:#a33a3a;--hd:#efe9da;--g:#f5f1e6}
@media (prefers-color-scheme:dark){:root{--bg:#171611;--fg:#ece7da;--mu:#a59f90;--bd:#3a372d;--d:#5fc283;--h:#e0a94a;--x:#e07a7a;--hd:#26241c;--g:#1f1d17}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 Georgia,'Times New Roman',serif}
.wrap{padding:18px 16px 60px;max-width:100%}
h1{font-size:22px;margin:0 0 6px}p.s{color:var(--mu);margin:2px 0 10px;max-width:900px}
.tools{display:flex;gap:14px;flex-wrap:wrap;margin:10px 0;align-items:center;font-size:14px}
button{font:inherit;background:var(--hd);color:var(--fg);border:1px solid var(--bd);border-radius:6px;padding:4px 10px;cursor:pointer}
.tw{overflow:auto;border:1px solid var(--bd);border-radius:8px;max-height:82vh}
table{border-collapse:separate;border-spacing:0;min-width:1500px;width:100%}
th,td{border-bottom:1px solid var(--bd);border-right:1px solid var(--bd);padding:6px 8px;vertical-align:top;text-align:left}
thead th{position:sticky;top:0;background:var(--hd);z-index:3;font-size:13px}
thead th small{display:block;font-weight:400;color:var(--mu);font-size:11px;margin-top:3px}
tr.g td{background:var(--g);cursor:pointer}
tr.g td.n{font-weight:700}
tr.m td{font-size:13px}tr.m{display:none}tbody.o tr.m{display:table-row}
td.ar{font-size:18px;direction:rtl;white-space:nowrap}
.v{line-height:1}.dot{display:inline-block;width:13px;height:13px;border-radius:50%;border:2px solid;vertical-align:-2px;box-sizing:border-box}.dot.d{background:var(--d);border-color:var(--d)}.dot.h{border-color:var(--h);background:linear-gradient(90deg,var(--h) 50%,transparent 50%)}.dot.x{border-color:var(--x)}
.r{font-size:13px}.w{font-size:11.5px;color:var(--mu);margin-top:2px}
.dim{opacity:.18}
.ft td{background:var(--hd);font-weight:700}
.leg span{margin-right:14px}
.sah{font-size:13px;max-width:900px;margin:4px 0}
"""
js = """
document.querySelectorAll('tr.g').forEach(function(tr){tr.addEventListener('click',function(){tr.parentNode.classList.toggle('o')})});
function setAll(o){document.querySelectorAll('tbody.gb').forEach(function(t){t.classList.toggle('o',o)})}
document.getElementById('ac').onclick=function(){setAll(true)};document.getElementById('kp').onclick=function(){setAll(false)};
function filt(){var on={};document.querySelectorAll('.fl').forEach(function(c){on[c.value]=c.checked});
document.querySelectorAll('td.c').forEach(function(td){td.classList.toggle('dim',!on[td.dataset.v])})}
document.querySelectorAll('.fl').forEach(function(c){c.onchange=filt});
"""
parts = ['<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>فلح müştak tablosu</title><style>%s</style><body><div class="wrap">' % css]
parts.append('<h1>فلح — müştak tablosu: kalıp × mana</h1>')
parts.append('<p class="s">Satırda kalıp, sütunda kökün sekiz manası (başlıkta her mananın sahnesi yazılı). Her hücrede o kalıbı o mananın sahnesine oturtup bakıyorum: sahnede bu kalıbın işleyeceği biri ya da bir şey var mı? Bir grubun satırına tıklayınca içindeki biçimler (toplam %d) açılır. Aynı vazifenin farklı şekilleri (fa\u2019l, fi\u2019l, fu\u2019l gibi) bu kökte ayrı bir mana ayrımı çıkarmıyor, bu yüzden aynı hükmü alır; tesniye, dişil ve çoğul biçimlerde mana sayılan bir varlık değil de bir hâl ise hüküm yarım dolu daireye düşer.</p>' % len(rows))
parts.append('<div class="tools leg"><span><i class="dot d"></i> sahnede tam oturuyor</span><span><i class="dot h"></i> oturuyor ama dolaylı ya da zayıf</span><span><i class="dot x"></i> sahnede karşılığı yok</span><button id="ac">Hepsini aç</button><button id="kp">Hepsini kapat</button><label><input type="checkbox" class="fl" value="d" checked> <i class="dot d"></i></label><label><input type="checkbox" class="fl" value="h" checked> <i class="dot h"></i></label><label><input type="checkbox" class="fl" value="x" checked> <i class="dot x"></i></label></div>')
parts.append('<div class="tw"><table><thead><tr><th>Kalıp</th><th>Arapça</th><th>Okunuş</th>')
for M in MANA:
    parts.append('<th>%s<small>%s</small></th>' % (E(M['ad']), E(M['sahne'])))
parts.append('</tr></thead>')
for g, gcells, members in out:
    parts.append('<tbody class="gb"><tr class="g"><td class="n" colspan="3">%s <span style="color:var(--mu);font-weight:400">(%d biçim)</span></td>' % (E(g), len(members)))
    for c in gcells:
        parts.append('<td class="c" data-v="%s"><div class="v"><i class="dot %s"></i></div><div class="r">%s</div><div class="w">%s</div></td>' % (cls[c[0]], cls[c[0]], E(c[1]), E(c[2])))
    parts.append('</tr>')
    for r, cs in members:
        parts.append('<tr class="m"><td>%s</td><td class="ar">%s</td><td>%s</td>' % (E(r['ad']), E(r['ar']), E(r['lat'])))
        for c in cs:
            parts.append('<td class="c" data-v="%s"><span class="v"><i class="dot %s"></i></span></td>' % (cls[c[0]], cls[c[0]]))
        parts.append('</tr>')
    parts.append('</tbody>')
parts.append('<tfoot><tr class="ft"><td colspan="3">%d biçim: tam / sınırlı / çelişkili sayısı</td>' % len(rows))
for mi in range(NM):
    parts.append('<td><i class="dot d"></i> %d · <i class="dot h"></i> %d · <i class="dot x"></i> %d<br><span style="font-weight:400;color:var(--mu)">çok manalı grup: %d</span></td>' % (cnt[mi][D], cnt[mi][H], cnt[mi][X], multi[mi]))
parts.append('</tr></tfoot></table></div></div><script>%s</script></body></html>' % js)
outp = HERE / 'suallesmis' / (K + '_mustak_tablosu.html')
outp.write_text(''.join(parts), encoding='utf-8')
print(len(rows), len(out), [dict(c) for c in cnt], multi)
