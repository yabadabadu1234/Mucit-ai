import sys, re, json, html, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'turetme_motoru'))
import istikak

K = 'فلح'
D, H, X = '●', '◐', '○'

MANA = [
 dict(id='m1', ad='yarmak', sahne='Saban demiri kuru toprağa batar; toprak iki yana açılır, arkasında bir yarık kalır. Yarma işi demirle yapılır, bir yerde yapılır, bir yapanı ve bir yapılanı vardır.',
  fiil_ad='yarma', yapan='yaran', yapilan='yarılan şey', yer='yarılan yer', vasita='yarma aleti (saban demiri)', biçim='yarma biçimi | yarılmış pâre, yarık',
  tafdil='daha çok yaran, daha yarık', tasgir='küçük yarık', sifat='yarılmış, yarık', mubalaga='çok yaran', mensub='yarmaya ait', sinai='yarıklık, yarma hâli',
  cins='yarık türü, yarıklar takımı', cem='yarıklar, yarma işleri', mimi='yarma işi | yarma yeri'),
 dict(id='m2', ad='toprağı sürmek, çiftçilik', sahne='Çiftçi yarılan toprağa tohum atar, mevsim boyunca aynı işi tekrarlar ve geçimini bundan sağlar. İş sürekli, vasıtası saban, yeri tarladır.',
  fiil_ad='toprağı sürüp ekme', yapan='çiftçi, ekinci', yapilan='sürülen toprak, ekilen tarla', yer='tarla', vasita='saban', biçim='sürme biçimi | karık (sürülmüş çizgi)',
  tafdil='daha iyi çiftçi, en çok süren', tasgir='küçük tarla, genç çiftçi', sifat='sürülmüş, ekilmiş', mubalaga='işi meslek edinmiş çiftçi', mensub='çiftçiliğe ait', sinai='çiftçilik',
  cins='çiftçi sınıfı, tarlalar', cem='çiftçiler, tarlalar', mimi='çiftçilik işi | ekim yeri'),
 dict(id='m3', ad='yarık hâli (yarık dudak, çatlak)', sahne='Kuruyan toprak, dudak veya baş derisi çatlar; yarık kimse yarmadan belirir ve durur. Yarık bir işin değil bir hâlin adıdır; bir uzuvda veya yüzeyde bulunur.',
  fiil_ad='yarık hâlinde bulunma', yapan='yarığı taşıyan (yarık dudaklı, çatlamış)', yapilan='—', yer='yarığın bulunduğu uzuv veya yüzey', vasita='yarığı doğuran sebep (kuruluk, sertlik)', biçim='çatlağın görünüşü',
  tafdil='daha yarık | yarık dudaklı (ayıp)', tasgir='küçük çatlak', sifat='yarığı olan, çatlak', mubalaga='çok çatlak', mensub='yarığa mensup', sinai='yarıklık',
  cins='çatlak türü', cem='çatlaklar', mimi='yarık hâli | yarığın yeri'),
 dict(id='m4', ad='kurtuluş, zafer, murâda erme', sahne='Yarılan yerden geçen, engelin ötesine ulaşır; çetin işi aşan murâda erer. Kurtuluş bir iş değil, erişilen bir hâldir; kurtulan kişi özneyi oluşturur.',
  fiil_ad='kurtuluşa erme', yapan='kurtulan, murâda eren', yapilan='kurtuluşa erdirilen', yer='kurtuluşa erilen yer (cennet)', vasita='kurtuluş vesilesi', biçim='kurtuluş hâli',
  tafdil='daha çok kurtulan', tasgir='küçük kurtuluş; özel ad (Fulayh)', sifat='kurtuluşa ermiş', mubalaga='çok kurtulan', mensub='kurtuluşa ait', sinai='kurtulmuşluk',
  cins='kurtulanlar topluluğu', cem='kurtulanlar, kurtuluşlar', mimi='kurtuluşa erme | kurtuluş yeri'),
 dict(id='m5', ad='bekâ, kalıcılık', sahne='Engeli aşan yok olmaz; geçidin ötesinde kalıcı olur. Bekâ bir hâldir, sürer, bir yurdu ve bir sebebi olur.',
  fiil_ad='kalıcılık', yapan='bâkî kalan', yapilan='bâkî kılınan', yer='bekâ yurdu', vasita='kalıcı kılan sebep', biçim='kalıcılık hâli',
  tafdil='daha kalıcı', tasgir='kısa süreli kalıcılık', sifat='bâkî', mubalaga='çok kalıcı', mensub='bekâya ait', sinai='bâkîlik',
  cins='bâkîler', cem='bekâlar', mimi='kalma işi | kalma yeri'),
 dict(id='m6', ad='sahûr (seher yemeği)', sahne='Oruç tutan kimse gün doğmadan seher yemeğini yer; orucun gücü onunla bâkî kalır. Yemek bir iştir, bir vakti ve bir yemeği vardır.',
  fiil_ad='seher yemeği yeme', yapan='sahur yiyen', yapilan='sahur olarak yenen yemek', yer='sahur vakti', vasita='sahur yemeği', biçim='sahurun yenişi',
  tafdil='daha çok sahur yiyen', tasgir='küçük sahur', sifat='sahurlu', mubalaga='çok sahur yiyen', mensub='sahura ait', sinai='sahurluk',
  cins='seher yemekleri', cem='sahurlar', mimi='sahur yeme | sahur vakti'),
 dict(id='m7', ad='hile (mekr)', sahne='Kamus: mekr ile kazanır yahut mekr ile kurtulur. Hile bir iştir; hileyle engel aşılır; bir yapanı, bir mağduru ve bir aracı vardır.',
  fiil_ad='hile yapma', yapan='hileci', yapilan='hileye uğrayan', yer='hile sahnesi', vasita='hile aracı', biçim='hilenin kuruluşu',
  tafdil='daha hilekâr', tasgir='küçük hile', sifat='hileli', mubalaga='çok hileci', mensub='hileye ait', sinai='hilekârlık',
  cins='hile türü', cem='hileler', mimi='hile yapma | hile yeri'),
 dict(id='m8', ad='bahş (pazarlıkta yapay artırma)', sahne='Kamus: satıcıyla danışıklı olan adam mala talip görünür ve fiyatı yapay biçimde yükseltir; gerçek alıcı bu baskıyla yüksek fiyata razı olur. Bir iştir, bir yapanı, bir malı ve bir pazarı vardır.',
  fiil_ad='pazarlıkta yapay fiyat artırma', yapan='fiyatı şişiren danışıklı alıcı', yapilan='fiyatı şişirilen mal', yer='pazar yeri', vasita='yapay talep (danışıklı alıcı)', biçim='şişirme biçimi',
  tafdil='daha çok şişiren', tasgir='küçük artırma', sifat='şişirilmiş', mubalaga='çok şişiren', mensub='bahşa ait', sinai='bahşçılık',
  cins='bahş türü', cem='bahşlar', mimi='artırma işi | pazar yeri'),
]
NM = len(MANA)

# ---- BÂBLAR: (verdict, fiil, gerekçe) ---------------------------------
BAB = {
'II': [
 (D,'iyice, çok yerde yarmak','II. bâb işin kesretini ve yoğunluğunu bildirir; geniş toprak veya çok parça yarmak gerekince yarma çoğalır.'),
 (D,'toprağı baştan başa sürmek','Tarla büyüdükçe sürme işi çoğalır; kesret vazifesi tutar.'),
 (D,'çatlatmak, yarık hâline getirmek','II. bâb lâzım hâli geçişli kılar; yarığı doğuran sebep (kuruluk, soğuk) bir şeyi yarık hâline getirebilir.'),
 (D,'kurtuluşa erdirmek, kurtarmak','Lâzım olan hâl II. bâbla geçişli kılınır; birini kurtuluşa erdiren bir fâil düşünülebilir.'),
 (D,'bâkî kılmak','Bekâ lâzım bir hâldir; II. bâb onu geçişli kılar: bir şeyi bâkî kılan olabilir.'),
 (H,'sahura uyandırmak, sahur yedirmek','Başkasını bir işe sokma (kausatif) vazifesi tutar; seher yemeği yedirilebilir, fakat yoğunluk vazifesi burada işlemez.'),
 (D,'iyice hile yapmak, hileyi çoğaltmak','Hile tekrarlanıp yoğunlaştırılabilir.'),
 (D,'fiyatı iyice şişirmek','Artırma adım adım çoğaltılabilir.')],
'III': [
 (D,'iki taraftan yarıp ortada buluşmak | birbirini yarıp koparmak | karşılıklı kesişip bölüşmek','Yarma iki uçtan yapılabilir (tünel); iki taraf birbirini yarıp ilişkiyi koparabilir; iki taraf kesişip payını bölüşebilir.'),
 (D,'aynı tarlayı iki uçtan sürüp birleşmek','İki çiftçi aynı tarlayı iki uçtan sürüp ortada buluşabilir; karşılıklı iş tutar.'),
 (H,'iki yarığın birbirine doğru ilerleyip birleşmesi','Yarık kendiliğinden ilerler; iki çatlağın birleşmesi karşılıklı gibi görünür, fakat iki taraf bilinçli iş yapmaz.'),
 (D,'kurtuluşta yarışmak | birbirini kurtarmak','Kurtuluşun yarışa dönüştüğü sahne vardır: "bugün üstün gelen felâh bulmuştur" (20:64); iki taraf birbirini de kurtarabilir.'),
 (H,'birbirinin kalıcılığına çalışmak','Bekâ bir hâl olduğu için karşılıklılık dolaylı kurulur.'),
 (D,'birlikte sahur yemek','Seher yemeği birlikte yenebilir; müşâreket vazifesi tutar.'),
 (D,'karşılıklı hile yapmak','İki taraf birbirini hileyle aldatabilir.'),
 (D,'karşılıklı fiyat pazarlığı yapmak','Pazarlık iki tarafın işidir; karşılıklılık tam tutar.')],
'IV': [
 (H,'yarık hâle girmek | yarma işini yaptırmak','IV. bâb hâle girmeyi veya girdirmeyi bildirir; yarılmış hâle girmek mümkündür, fakat yarma kendisi bir iş olduğundan bu bâb işi değil sonucu verir.'),
 (H,'ekim mevsimine girmek','Bir zaman veya hâle girmek vazifesi tutar; sürme işinin hâli ancak mevsimdir.'),
 (D,'yarık hâline girmek','Dışarıdan bir iş olmadan bir hâle girmek vazifesi tam tutar: çatlamak.'),
 (D,'kurtuluş hâline girmek | kurtuluşa erdirmek','Yarılan yerden geçen kurtuluş hâline girer; Kur\'ân bu kökü yalnız bu bâbla kullanır (kırk yerde).'),
 (D,'bâkî hâle girmek | bâkî kılmak','Hâle girme vazifesi bekâda tam tutar.'),
 (D,'seher vaktine girmek','IV. bâb zamana girmeyi de bildirir; seher vaktine girmek bu vazifeye girer.'),
 (H,'hileli hâle girmek','Hile bir iştir; hâle girme ancak hilekâr olma durumuna işaret edebilir.'),
 (H,'artırma hâline girmek','Fiyat şişirme bir iştir; hâle girme ancak pazarlığın başlaması gibi dolaylı kurulur.')],
'V': [
 (D,'yavaş yavaş yarılmak, yarıla yarıla açılmak','V. bâb işin tedrîcen ve çabayla olmasını bildirir; taş çatlayıp yavaş yavaş açılır.'),
 (H,'çiftçiliğe soyunmak','V. bâb kendini bir işe vermeyi bildirir; çiftçiliğe soyunmak mümkündür fakat sürme işi bunu zorunlu kılmaz.'),
 (D,'yarıla yarıla açılmak (çatlağın büyümesi)','Çatlak zamanla büyür; tedrîc vazifesi tutar.'),
 (H,'kurtuluşa çalışmak, kurtulmuş gibi görünmek','Kurtuluş bir hâl olduğu için çaba ancak dolaylı kurulur.'),
 (H,'kalıcı olmaya çalışmak','Çaba vazifesi bekâda dolaylıdır.'),
 (D,'sahura hazırlanmak, kendini sahura vermek','Seher yemeği için hazırlık yapılır; kendini işe verme vazifesi tutar.'),
 (D,'hileye başvurmak, kendini hileye vermek','Hileye başvurmak bir çabadır; vazife tutar.'),
 (H,'fiyatı yavaş yavaş şişirmek','Tedrîc vazifesi tutar, fakat bahş bir defalık danışıklı hamledir.')],
'VI': [
 (H,'birbirini yarmak | yarılmış gibi görünmek','VI. bâb karşılıklılığı veya yapar görünmeyi bildirir; iki taraf birbirini yarabilir, fakat birbirine yarıp bitişmek III. bâbın vazifesidir.'),
 (H,'karşılıklı sürüm yarışı','Sürme yarışı karşılıklı iş sayılabilir, fakat yarış III. bâbın vazifesidir.'),
 (H,'yarığı varmış gibi görünmek','Yapar görünme vazifesi kusur taklidinde mümkündür.'),
 (D,'kendini kurtulmuş göstermek | birbirine kurtuluş dilemek','Yapar görünme vazifesi kurtuluşta tam tutar.'),
 (H,'birbirinin bekâsını dilemek','Karşılıklı dilek, dolaylı bir vazifedir.'),
 (D,'karşılıklı sahur yemek, birbirini sahura çağırmak','Karşılıklılık seher yemeğinde tam tutar.'),
 (D,'birbirini hileyle aldatmak','Karşılıklı hile tam tutar.'),
 (D,'birbirinin fiyatını şişirmek','Karşılıklı şişirme mümkündür.')],
'VII': [
 (D,'kendiliğinden yarılmak','VII. bâb işin kendiliğinden olmasını bildirir; kuruyan toprak kimse yarmadan yarılır.'),
 (H,'sürülmeye elverişli hâle gelmek','Toprak yumuşayıp sürülmeye elverişli olabilir; fakat sürmek bilinçli bir işti.'),
 (D,'çatlağın kendiliğinden belirmesi','Çatlak hiçbir işin sonucu değil, bir oluştur; vazife tam tutar.'),
 (H,'kendiliğinden kurtuluş hâline girmek','Dışarıdan iş olmadan kurtuluşa girmek ancak sınırlı kurulur.'),
 (H,'kendiliğinden kalıcı olmak','Bekâ kendiliğinden olabilir, fakat bu manada sebep her zaman vardır.'),
 (X,'—','Sahur yemek bir irade işidir; kendiliğinden yenmez.'),
 (X,'—','Hile kasıt ister; kendiliğinden olmaz.'),
 (X,'—','Fiyat şişirme kasıtlı bir hamledir; kendiliğinden olmaz.')],
'VIII': [
 (D,'kendi payına yarıp almak','VIII. bâb işin kendi lehine yapılmasını bildirir; bir şeyi yarıp bir parçasını kendine ayırmak tam tutar.'),
 (D,'kendi tarlasını sürmek, kendi hesabına ekmek','Kendi hesabına sürmek tam tutar.'),
 (H,'kendini çatlatmak','Kendi eliyle çatlatmak mümkündür fakat nadirdir.'),
 (D,'kendi için kurtuluşu elde etmek','Kendi lehine kurtuluşu elde etmek tam tutar.'),
 (H,'kendine kalıcılık kazandırmak','Dolaylı kurulur.'),
 (D,'kendine seher yemeği hazırlamak','Kendi hesabına hazırlama tam tutar.'),
 (D,'kendi çıkarına hile yapmak','Kendi lehine hile tam tutar.'),
 (D,'kendi lehine fiyatı şişirmek','Kendi lehine şişirme tam tutar.')],
'IX': [
 (X,'—','IX. bâb ayıp veya renk hâline girmeyi bildirir; yarmak bir eylemdir, hâl değil.'),
 (X,'—','Sürmek bir iştir; ayıp veya renk hâli değildir.'),
 (D,'yarık dudaklı hâlini almak','Yarık bir ayıp hâlidir; ayıp hâline girme vazifesi tam tutar.'),
 (X,'—','Kurtuluş ne ayıp ne renktir.'),
 (X,'—','Bekâ ne ayıp ne renktir.'),
 (X,'—','Sahur ne ayıp ne renktir.'),
 (H,'hileci hâlini almak','Hilekârlık huy olarak bir ayıp hâlidir; ancak dolaylı kurulur.'),
 (X,'—','Fiyat şişirme bir ayıp hâli değildir.')],
'X': [
 (D,'yarılmasını istemek','X. bâb talebi bildirir; bir şeyin yarılması istenebilir.'),
 (D,'toprağın sürülmesini istemek','Sürülmesini isteme tam tutar.'),
 (H,'bir şeyi yarık saymak, yarık bulmak','X. bâbın ikinci vazifesi bir şeyi öyle bulmak ve saymaktır; yarık hâli istenmez, fakat yarık saymak mümkündür.'),
 (D,'kurtuluş dilemek','Kurtuluş dilemek tam tutar.'),
 (D,'kalıcılık dilemek','Bekâ dilemek tam tutar.'),
 (D,'sahur istemek','Seher yemeği istenebilir.'),
 (H,'hileyi uygun saymak','Hileden yardım istemek ancak dolaylıdır.'),
 (H,'artırmayı istemek','Danışıklı artırma talep edilebilir, fakat bu gizli bir hamledir.')],
'XI': [(H,'iyiden iyiye yarık hâline girmek','XI. bâb IX. bâbın şiddet hâlidir; yarık ayıp hâli olduğu için şiddeti düşünülebilir.')]+[(X,'—','XI. bâb ayıp ve renk hâlinin şiddetini bildirir; bu mana ayıp veya renk hâli değildir.')]*7,
'XII': [(H,'iyiden iyiye yarık hâline girmek (şiddetli)','XII. bâb de ayıp hâlinin şiddet derecesini bildirir.')]+[(X,'—','XII. bâb ayıp ve renk hâlinin şiddetini bildirir; bu mana ayıp veya renk hâli değildir.')]*7,
'XIII': [(H,'iyiden iyiye yarık hâline girmek (azamî şiddet)','XIII. bâb ayıp hâlinin en üst şiddetini bildirir.')]+[(X,'—','XIII. bâb ayıp ve renk hâlinin şiddetini bildirir; bu mana ayıp veya renk hâli değildir.')]*7,
}
LAZIM = {'V','VI','VII','IX','XI','XII','XIII'}

# ---- SÜLÂSÎ VE ÖTEKİ VAZİFELER ---------------------------------------
KIND = {
 'fail':     ('işi yapanı bildirir','yapan', D+D+H+D+H+D+D+D),
 'meful':    ('işin üzerine geçtiği şeyi bildirir','yapilan', D+D+X+H+H+D+D+D),
 'mekan':    ('işin yapıldığı yeri veya zamanı bildirir','yer', D+D+D+H+D+D+H+D),
 'alet':     ('işin görüldüğü vasıtayı bildirir','vasita', D+D+H+D+D+D+D+H),
 'merre':    ('işin bir defa yapılmasını bildirir','fiil_ad', D+D+H+D+H+D+D+D),
 'heyet':    ('işin yapılış biçimini veya sonucunu bildirir','biçim', D+D+D+H+H+D+D+D),
 'tafdil':   ('derecenin üstünü bildirir; ayıpta nitelik adıdır','tafdil', D+D+D+D+D+H+D+D),
 'tasgir':   ('küçüklük, sevgi veya özel ad bildirir','tasgir', D+D+D+H+H+D+D+D),
 'mimi':     ('eylemin adını ve yerini bildirir','mimi', D+D+H+H+H+D+D+D),
 'sifat':    ('kalıcı bir vasfı bildirir','sifat', H+H+D+D+D+X+H+X),
 'mubalaga': ('işi çok veya sürekli yapanı bildirir','mubalaga', D+D+X+H+X+H+D+D),
 'mensub':   ('ona ait olanı bildirir','mensub', D+D+D+D+D+D+D+D),
 'sinai':    ('soyut ad, hâl ve nitelik bildirir','sinai', H+D+D+D+D+H+D+H),
 'ismasdar': ('eylemin adını başka şekilde tekrarlar','fiil_ad', H*8),
 'ismcins':  ('toplu ad veya tür adı bildirir','cins', D+D+D+H+H+D+D+D),
 'cem':      ('çokluk bildirir','cem', D+D+D+H+H+D+D+D),
 'masdar_I': ('eylemin veya hâlin adını bildirir','fiil_ad', D*8),
}
NEDEN = {
 ('fail',2):'Yarık kimse yarmadan belirir; yarığı taşıyan işi yapan değil hâli taşıyandır.',
 ('fail',4):'Bekâda yapan değil, bâkî kalan vardır; iş yapılmaz, hâl sürer.',
 ('meful',2):'Yarık bir hâldir; üzerine bir iş geçmez.',
 ('meful',3):'Kurtuluş lâzım bir hâldir; kurtuluşa uğrayan bir nesne yoktur. Başkasını kurtuluşa erdirmek için geçişli bâb (IV) gerekir.',
 ('meful',4):'Bekâ lâzım bir hâldir; bâkî kılınan ancak geçişli bâbla çıkar.',
 ('mekan',3):'Kurtuluşa erilen yer cennettir; Cebel Lisân\'dan "cennet ehline müflihûn denir" diye aktarır; yer bir sahneye bağlı, ancak mana yerden çok hâldir.',
 ('mekan',6):'Hile bir sahnede olur ama bu sahne mananın özünü taşımaz.',
 ('alet',2):'Yarığı doğuran şey bir araç değil bir sebeptir (kuruluk, sertlik).',
 ('alet',7):'Yapay talep bir araçtır, fakat bir kişi üzerinden yürüdüğü için vasıtadan çok fâile benzer.',
 ('merre',2):'Yarık bir oluştur; "bir defalık yarık" ancak çatlamanın başladığı anı gösterir.',
 ('merre',4):'Bekâ süreklidir; bir defaya sığmaz.',
 ('heyet',3):'Kurtuluşun biçimi, ancak hâlin görünüşü olarak anlaşılır.',
 ('heyet',4):'Bekâ hâlin devamıdır; görünüşü ayrı bir mana vermez.',
 ('tafdil',5):'Sahurda derece kurulabilir (daha çok yiyen) fakat mana dereceyi değil yemeği öne çıkarır.',
 ('tasgir',3):'Kurtuluşun küçültmesi ancak özel ad olarak (Fulayh) anlam kazanır.',
 ('tasgir',4):'Bekânın küçültmesi (kısa süreli kalıcılık) çelişkiye yakındır; ancak soyut kurulur.',
 ('mimi',2):'Yarık bir iş değil hâldir; eylem adı ve yeri ancak dolaylı kurulur.',
 ('mimi',3):'Kurtuluş iş değil hâldir; eylem adı dolaylıdır.',
 ('mimi',4):'Bekâ iş değil hâldir; eylem adı dolaylıdır.',
 ('sifat',0):'Yarmak bir iştir; kalıcı vasıf ancak sonucu (yarılmış) üzerinden kurulur.',
 ('sifat',1):'Sürme bir iştir; vasıf ancak sonucu (sürülmüş) üzerinden kurulur.',
 ('sifat',5):'Sahur bir yemektir; ona ait kalıcı bir vasıf yoktur.',
 ('sifat',6):'Hile huy olarak kalıcı vasıf olabilir (hileli, hilekâr) fakat bu eylemden değil huydan çıkar.',
 ('sifat',7):'Fiyat şişirme bir hamledir; kalıcı vasıf vermez.',
 ('mubalaga',2):'Yarık hâlinin işini yapan kimse yoktur; çokluk nitelik olarak kurulur (çok çatlak).',
 ('mubalaga',3):'Kurtulan çok kurtulamaz; ancak sıfat olarak kurulur.',
 ('mubalaga',4):'Bekâda iş yoktur; çok bâkî kalma kavramı iş değil derecedir.',
 ('mubalaga',5):'Sahur yemek bir iştir ama sürekli yapılmaz; ancak mevsimliktir.',
 ('sinai',0):'Yarma eylemi için soyut ad "yarma"nın kendisidir; yeni mana vermez.',
 ('sinai',5):'Sahurluk, sahurun kendisi olarak anlaşılır; yeni mana vermez.',
 ('sinai',7):'Bahşçılık, ancak bahş yapanın niteliği olarak kurulur.',
}
for mi in range(NM):
    NEDEN[('ismasdar',mi)]='Bu kalıp eylemin adını başka şekille tekrarlar; bu manada yeni bilgi vermez, fakat çelişkili de değildir.'
for mi in (3,4):
    NEDEN[('ismcins',mi)]='Kurtuluş ve bekâ sayılan şeyler değil hâllerdir; toplu ad ancak kurtulanlar/ bâkîler gibi kişi topluluğu olarak kurulur.'
    NEDEN[('cem',mi)]='Kurtuluş ve bekâ hâl adlarıdır; çokluk ancak ayrı ayrı olaylar için kurulur (kurtuluşlar).'

OKGER = {
 'fail':'Sahnede işi yapan vardır: {x}.',
 'meful':'İş bir şey üzerine geçer: {x}.',
 'mekan':'Sahnenin bir yeri veya vakti vardır: {x}.',
 'alet':'İş bir vasıtayla görülür: {x}.',
 'merre':'İş bir defa yapılabilir: bir defalık {x}.',
 'heyet':'İşin bir biçimi vardır: {x}.',
 'tafdil':'Mana derece kabul eder: {x}.',
 'tasgir':'Mana küçültülebilir: {x}.',
 'mimi':'Eylem adı ve yeri birlikte kurulur: {x}.',
 'sifat':'Mana kalıcı bir vasıftır: {x}.',
 'mubalaga':'İşi çok veya sürekli yapan düşünülür: {x}.',
 'mensub':'Her ismin nisbeti kurulur: {x}.',
 'sinai':'Mana soyut ad olarak kurulur: {x}.',
 'ismcins':'Mana tür veya topluluk olarak sayılır: {x}.',
 'cem':'Mana sayılabilen varlıktır; çokluğu kurulur: {x}.',
 'masdar_I':'Mana, eylemin veya hâlin adı olarak kurulur: {x}.',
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
    M = MANA[mi]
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
                return (X,'—','Bu bâb lâzımdır; işin üzerine geçtiği bir şey yoktur. '+why)
            rd = ' | '.join('şu işe uğrayan: '+f for f in first)
        elif kind == 'mekan_bab':
            rd = ' | '.join('yeri veya vakti: '+f for f in first)
            if bab in LAZIM and v == D: v = H; why += ' Lâzım bâbın yeri ancak harf-i cerle kurulur.'
        if v == X: rd = '—'
        return (v, rd, why)
    tarif, field, mat = KIND[kind]
    v = mat[mi]
    if kind == 'sinai' and False: pass
    x = M[field]
    if v == D:
        why = tarif.capitalize()+'. '+OKGER[kind].format(x=x)
        rd = x
    else:
        why = tarif.capitalize()+'. '+NEDEN[(kind,mi)]
        rd = x if v == H else '—'
    if kind == 'masdar_I':
        why = OKGER[kind].format(x=x) + ' Şekil farkı bu kökte mana farkı üretmez; hepsi aynı eylemin veya hâlin adıdır.'
    return (v, rd, why)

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
    if sy == 'P' and v == D: nv = H
    note = {'ikili':'ikili','müennes':'dişil','çoğul':'çoğul'}[mod]
    if sy == 'P' and v == D:
        why = why+' ('+note+') Bu mana sayılan bir varlık değil bir hâl olduğundan '+note+' biçim ancak ayrı olaylar için kurulur.'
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
parts.append('<p class="s">Satır: kalıp (66 vazife grubu, toplam %d biçim). Sütun: kökün sekiz manası. Hücre: o kalıbın o manada mümkün olup olmadığı, çıkan mana (birden çoksa | ile ayrılır) ve aklî gerekçe. Gerekçe yalnız kalıbın vazifesi ile manaya ait sahnenin karşılaştırılmasıdır; tanık, semâî veya işitilmişlik gerekçe olarak kullanılmamıştır. Bir grubun satırına tıklayınca o gruptaki biçimler açılır; şekil varyantları (tesniye, müennes, cem’) grubun hükmünü miras alır, mana sayılan bir varlık değilse yarım dolu daireye düşer.</p>' % len(rows))
parts.append('<div class="tools leg"><span><i class="dot d"></i> mümkün, mana tam</span><span><i class="dot h"></i> mümkün, dolaylı veya sınırlı</span><span><i class="dot x"></i> mantıken çelişkili</span><button id="ac">Hepsini aç</button><button id="kp">Hepsini kapat</button><label><input type="checkbox" class="fl" value="d" checked> <i class="dot d"></i></label><label><input type="checkbox" class="fl" value="h" checked> <i class="dot h"></i></label><label><input type="checkbox" class="fl" value="x" checked> <i class="dot x"></i></label></div>')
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
