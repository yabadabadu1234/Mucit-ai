import sys, re, json, html, pathlib, collections
import sys as _s, pathlib as _p; _s.path.insert(0, str(next(q / 'alet' for q in _p.Path(__file__).resolve().parents if (q / 'alet' / 'yollar.py').exists())))
import yollar as Y
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'turetme_motoru'))
import istikak

K = 'فلح'
D, H, X = '●', '◐', '○'

MANA = [
 dict(id='m1', ad='yarmak', sahne='Güz sonunda kıraç bir tarlanın başında bir çiftçi durur; öküzlerin boynunda boyunduruk gıcırdar, saban demiri toprağa gömülür. Toprak iki yana ayrılıp kabarır ve geride upuzun bir karık kalır. Yaran çiftçi, yarılan toprak, yaran demir ve geriye kalan yarık bu sahnede bir aradadır.',
  fiil_ad='yarma', yapan='yaran', yapilan='yarılan şey', yer='yarılan yer', vasita='yarma aleti (saban demiri)', biçim='yarma biçimi | yarılmış pâre, yarık',
  tafdil='daha çok yaran, daha yarık', tasgir='küçük yarık', sifat='yarılmış, yarık', mubalaga='çok yaran', mensub='yarmaya ait', sinai='yarıklık, yarma hâli',
  cins='yarık türü, yarıklar takımı', cem='yarıklar, yarma işleri', mimi='yarma işi | yarma yeri'),
 dict(id='m2', ad='toprağı sürmek, çiftçilik', sahne='Aynı çiftçi mevsimden mevsime aynı işi görür: sürer, tohumu atar, yağmuru bekler, başak sarardığında orağı vurur. İş artık bir sanat ve bir geçim vesilesidir; mahalli tarla, âleti saban, mahsulü ekindir.',
  fiil_ad='toprağı sürüp ekme', yapan='çiftçi, ekinci', yapilan='sürülen toprak, ekilen tarla', yer='tarla', vasita='saban', biçim='sürme biçimi | karık (sürülmüş çizgi)',
  tafdil='daha iyi çiftçi, en çok süren', tasgir='küçük tarla, genç çiftçi', sifat='sürülmüş, ekilmiş', mubalaga='işi meslek edinmiş çiftçi', mensub='çiftçiliğe ait', sinai='çiftçilik',
  cins='çiftçi sınıfı, tarlalar', cem='çiftçiler, tarlalar', mimi='çiftçilik işi | ekim yeri'),
 dict(id='m3', ad='yarık hâli (yarık dudak, çatlak)', sahne='Yaz sonunda susuz kalan tarla kurur ve çatlar; kış rüzgârında bir dudak yarılır. Ortada yaran bir kimse yoktur, yarık kendi hâlinde durur. Burada fiil yoktur, hâl vardır; bir de o hâli taşıyan toprak yahut dudak.',
  fiil_ad='yarık hâlinde bulunma', yapan='yarığı taşıyan (yarık dudaklı, çatlamış)', yapilan='—', yer='yarığın bulunduğu uzuv veya yüzey', vasita='yarığı doğuran sebep (kuruluk, sertlik)', biçim='çatlağın görünüşü',
  tafdil='daha yarık | yarık dudaklı (ayıp)', tasgir='küçük çatlak', sifat='yarığı olan, çatlak', mubalaga='çok çatlak', mensub='yarığa mensup', sinai='yarıklık',
  cins='çatlak türü', cem='çatlaklar', mimi='yarık hâli | yarığın yeri'),
 dict(id='m4', ad='kurtuluş, zafer, murâda erme', sahne='Önünde aşılmaz görünen bir engel durur: yüksek bir sur, taşkın bir nehir, bir düşman safı. Biri bir gedik bulur, geçer ve öte yakaya ulaşır. Kurtuluş burada bir iş değil, erilen bir hâldir; özne ise o hâle eren kimsedir.',
  fiil_ad='kurtuluşa erme', yapan='kurtulan, murâda eren', yapilan='kurtuluşa erdirilen', yer='kurtuluşa erilen yer (cennet)', vasita='kurtuluş vesilesi', biçim='kurtuluş hâli',
  tafdil='daha çok kurtulan', tasgir='küçük kurtuluş; özel ad (Fulayh)', sifat='kurtuluşa ermiş', mubalaga='çok kurtulan', mensub='kurtuluşa ait', sinai='kurtulmuşluk',
  cins='kurtulanlar topluluğu', cem='kurtulanlar, kurtuluşlar', mimi='kurtuluşa erme | kurtuluş yeri'),
 dict(id='m5', ad='bekâ, kalıcılık', sahne='Geçip kurtulan yok olmaz; öte yakada durur ve kalır. Bekâ bir hâldir; devam eder, bir yurdu ve bir sebebi bulunur.',
  fiil_ad='kalıcılık', yapan='bâkî kalan', yapilan='bâkî kılınan', yer='bekâ yurdu', vasita='kalıcı kılan sebep', biçim='kalıcılık hâli',
  tafdil='daha kalıcı', tasgir='kısa süreli kalıcılık', sifat='bâkî', mubalaga='çok kalıcı', mensub='bekâya ait', sinai='bâkîlik',
  cins='bâkîler', cem='bekâlar', mimi='kalma işi | kalma yeri'),
 dict(id='m6', ad='sahûr (seher yemeği)', sahne='Oruç tutan kimse şafaktan evvel kalkar, yemeğini yer ve gündüz tutacağı orucun kuvvetini ondan alır. Yemek bir iştir, vakti seherdir, yenen şey sahurdur.',
  fiil_ad='seher yemeği yeme', yapan='sahur yiyen', yapilan='sahur olarak yenen yemek', yer='sahur vakti', vasita='sahur yemeği', biçim='sahurun yenişi',
  tafdil='daha çok sahur yiyen', tasgir='küçük sahur', sifat='sahurlu', mubalaga='çok sahur yiyen', mensub='sahura ait', sinai='sahurluk',
  cins='seher yemekleri', cem='sahurlar', mimi='sahur yeme | sahur vakti'),
 dict(id='m7', ad='hile (mekr)', sahne='Kamus’un bildirdiğine göre kapı kapalıdır ve kuvvetle açılamaz; kurnaz adam kapıdan değil hileden geçer, hileyle kazanır yahut hileyle kurtulur. Burada hileyi kuran, aldanan ve hileye vasıta olan bir şey bulunur.',
  fiil_ad='hile yapma', yapan='hileci', yapilan='hileye uğrayan', yer='hile sahnesi', vasita='hile aracı', biçim='hilenin kuruluşu',
  tafdil='daha hilekâr', tasgir='küçük hile', sifat='hileli', mubalaga='çok hileci', mensub='hileye ait', sinai='hilekârlık',
  cins='hile türü', cem='hileler', mimi='hile yapma | hile yeri'),
 dict(id='m8', ad='bahş (pazarlıkta yapay artırma)', sahne='Kamus’un bildirdiğine göre pazarda satıcıyla anlaşmış bir adam mala talip görünür ve fiyatı yapay olarak yükseltir; gerçek alıcı bu baskı altında yüksek fiyata razı olur. İşte yapan, mal ve pazar bulunur.',
  fiil_ad='pazarlıkta yapay fiyat artırma', yapan='fiyatı şişiren danışıklı alıcı', yapilan='fiyatı şişirilen mal', yer='pazar yeri', vasita='yapay talep (danışıklı alıcı)', biçim='şişirme biçimi',
  tafdil='daha çok şişiren', tasgir='küçük artırma', sifat='şişirilmiş', mubalaga='çok şişiren', mensub='bahşa ait', sinai='bahşçılık',
  cins='bahş türü', cem='bahşlar', mimi='artırma işi | pazar yeri'),
]
NM = len(MANA)

# ---- LİSANS ŞARTLARI: her satırın başında bir defa yazılır ------------------
COND_BAB = {
 'II':  'İkinci bâbın şartı: ya fiilin kesret kabul etmesidir (kısımlara ayrılır, tekrar edilir yahut birden çok mahalle ve mef\'ûle yayılır); ya da lâzım bir hâlin başkasına yaşatılabilmesidir (ta\'diye, yani geçişli kılma).',
 'III': 'Üçüncü bâbın şartı: iki tarafın fiili birbirine karşı yahut beraberce yürütebilmesidir (müfâ\'ale ve müşâreket).',
 'IV':  'Dördüncü bâbın şartı: mananın bir hâle girmeyi yahut girdirmeyi ifade edebilmesidir.',
 'V':   'Beşinci bâbın şartı: fiilin tedricen yahut gayretle husûl bulması ve kendini işe vermenin (tekellüf) mefhum olmasıdır.',
 'VI':  'Altıncı bâbın şartı: karşılıklılığın yahut yapar görünmenin (tezâhür) mefhum olmasıdır.',
 'VII': 'Yedinci bâbın şartı: fiilin fâil söz konusu olmaksızın kendiliğinden husûl bulabilmesidir (mutâvaa).',
 'VIII':'Sekizinci bâbın şartı: fiilin yapanın kendi lehine yahut kendi hissesine yapılabilmesidir (ittihâz).',
 'IX':  'Dokuzuncu bâbın şartı: mananın ayıp yahut renk gibi kalıcı bir hâle girmeyi ifade edebilmesidir.',
 'X':   'Onuncu bâbın şartı: mananın talep edilebilmesi yahut bir şeyin öyle bulunup sayılabilmesidir.',
 'XI':  'On birinci bâbın şartı: dokuzuncu bâbın ifade ettiği hâlin şiddetinin tasavvur edilebilmesidir.',
 'XII': 'On ikinci bâbın şartı: dokuzuncu bâbın ifade ettiği hâlin şiddetinin tasavvur edilebilmesidir.',
 'XIII':'On üçüncü bâbın şartı: dokuzuncu bâbın ifade ettiği hâlin şiddetinin tasavvur edilebilmesidir.',
}
COND_BABVAZ = {
 'masdar_bab': 'Vazife şartı: bâbın ifade ettiği işin bir ad olarak tutulabilmesidir.',
 'merre_bab':  'Vazife şartı: bâbın ifade ettiği işin bir defa yapılıp biten, sayılabilir bir birim olabilmesidir.',
 'fail_bab':   'Vazife şartı: bâbın ifade ettiği işi yapan bir öznenin bulunmasıdır.',
 'meful_bab':  'Vazife şartı: bâbın ifade ettiği işin kendi dışında bir mef\'ûle geçmesidir.',
 'mekan_bab':  'Vazife şartı: bâbın ifade ettiği işin bir mahalde yahut vakitte cereyan etmesidir.',
}
COND = {
 'masdar_I': 'Şart: mananın bir fiil yahut hâl adı olabilmesidir. (Bu grubun yirmi dokuz şekli bu kökte ayrı bir mana ayrımı doğurmaz; hepsi aynı hükmü alır.)',
 'fail':     'Şart: işin bir öznesinin (yapanın yahut hâlin taşıyıcısının) bulunmasıdır.',
 'meful':    'Şart: fiilin kendi dışındaki bir mef\'ûle geçmesidir (ta\'addî).',
 'mekan':    'Şart: hâdisenin muayyen bir mahalde yahut vakitte vukû bulmasıdır.',
 'alet':     'Şart: hâdisenin bir vasıta ile vukû bulmasıdır.',
 'merre':    'Şart: hâdisenin bir defa olup biten, sayılabilir ve sınırlı bir birim olmasıdır.',
 'heyet':    'Şart: hâdisenin birden çok yapılış tarzının yahut bir görünüşünün bulunmasıdır.',
 'tafdil':   'Şart: mananın derece kabul etmesidir; ayıp ifade ediyorsa mahallinde kalıcı bir noksanın bulunmasıdır.',
 'tasgir':   'Şart: mananın küçültülebilir bir ölçüye sahip olmasıdır (yahut sevgi ve özel ad için müsait olmasıdır).',
 'mimi':     'Şart: mananın hem bir fiil adını hem bir mahal ifade edebilmesidir.',
 'sifat':    'Şart: mananın öznenin kalıcı bir sıfatı olabilmesidir.',
 'mubalaga': 'Şart: mananın öznenin işi çok yahut sürekli yapması olarak kurulabilmesidir.',
 'mensub':   'Şart yoktur; nisbet her isme gelir. Hudut mananın kendisinde değil, bağın mahiyetinde aranır.',
 'sinai':    'Şart: mananın soyut bir vasıf adına dönüşebilmesidir.',
 'ismasdar': 'Şart: fiilin iki ad alabilmesidir: işin kendisi ve işin bıraktığı mahsul.',
 'ismcins':  'Şart: mananın bir tür yahut fert kümesi teşkil edebilmesidir.',
 'cem':      'Şart: mananın sayılabilir ferdlerinin bulunmasıdır.',
}

# ---- BÂBLAR: (hüküm, fiil, gerekçe) -------------------------------------
BAB = {
'II': [
 (D,'iyice, çok yerde yarmak','Yarmanın mef\'ûlü uzamlıdır (tarla, kaya); her darbe onun bir kısmını yarar ve işin başka bölgelerde tekrarı lâzım gelir. Fiil kısımlara ayrılır ve yayılır; kesret şartı tahakkuk eder.'),
 (D,'tarlayı baştan başa sürmek','Tarla kısımlara, sürme ardışık turlara ayrılır; tarla büyüdükçe işin kapsamı genişler. Kesret şartı tahakkuk eder.'),
 (D,'çatlatmak, yarık hâline getirmek','Yarık lâzım bir hâldir; lâkin onu doğuran sebepler (kuruluk, soğuk, güneş) vardır ve bir şeyi bu hâle sokan sebep fâil gibi ifade edilebilir. Şart, ta\'diye cihetinden tahakkuk eder; kesret bu manada aranmaz.'),
 (D,'kurtuluşa erdirmek, kurtarmak','Kurtuluş lâzım bir hâldir ve mef\'ûl almaz; lâkin bir başkası, engelin ötesine geçişi temin ederek birini kurtuluşa erdirebilir. Şart ta\'diye cihetinden tahakkuk eder.'),
 (D,'bâkî kılmak','Bekâ lâzım bir hâldir; bir şeyi bâkî kılan bir fâil tasavvur edilebilir. Şart ta\'diye cihetinden tahakkuk eder.'),
 (H,'sahura kaldırmak, sahur yedirmek','Başkasını sahura kaldıran ve yedirenin fiili ta\'diye sayılır; lâkin bir öğünün kesretlendirilmesi mefhum değildir. Şart yalnız ta\'diye cihetinden tahakkuk eder ve bu cihet sahura mahsus bir şey söylemediğinden dolaylıdır.'),
 (D,'hileyi çoğaltmak, iyiden iyiye hile yapmak','Hile, peşpeşe hamlelerle derinleştirilebilir (oyun üstüne oyun); fiil tekrar edilebilir, kesret şartı tahakkuk eder.'),
 (D,'fiyatı iyice şişirmek','Fiyat artırma, basamak basamak yükselen bir hamle silsilesidir; fiil kısımlara ayrılır ve tekrar edilir, kesret şartı tahakkuk eder.')],
'III': [
 (D,'iki taraftan yarıp ortada buluşmak | birbirini yarıp koparmak | karşılıklı kesişip bölüşmek','Yarma, iki fâil tarafından karşı uçlardan yürütülebilir (tünel); iki taraf birbirine karşı da uygulayabilir (aralarındaki bağı yarıp koparmak); yahut mef\'ûl iki tarafın hissesine ayrılabilir. Üç okuma da karşılıklılık şartını tahakkuk ettirir.'),
 (D,'aynı tarlayı iki uçtan sürüp birleşmek','İki çiftçi aynı tarlayı iki uçtan sürüp ortada birleşebilir yahut sürmede müsabaka edebilir; karşılıklılık tahakkuk eder.'),
 (H,'iki yarığın birbirine doğru ilerleyip birleşmesi','İki çatlak birbirine yaklaşıp birleşebilir; lâkin çatlak irade taşımadığından karşı taraf rolünü bilinçli olarak üstlenmez. Şart zâhiren tahakkuk eder, hakîkaten tahakkuk etmez.'),
 (D,'kurtuluşta yarışmak | birbirini kurtarmak','Kurtuluş müsabakaya dönüşebilir: "bugün üstün gelen felâh bulmuştur" (20:64) ibaresinde iki taraf vardır ve biri öbürünü geçer. İki kişi birbirini de kurtarabilir. Karşılıklılık tahakkuk eder.'),
 (H,'birbirinin kalıcılığına çalışmak','İki taraf birbirinin bekâsına çalışabilir; lâkin bekâ bir hâl olduğundan karşılıklılık hâlin kendisine değil, ona yönelik gayrete taalluk eder. Şart dolaylı tahakkuk eder.'),
 (D,'birlikte sahur yemek','Sofrada birkaç kişi beraberce sahur yer; rol değişimi bulunmasa da eşzamanlı yürütme (müşâreket) şartın zayıf bir şeklidir. Şart tahakkuk eder.'),
 (D,'karşılıklı hile yapmak','İki taraf da diğerine hile yapabilir; rolleri simetriktir. Şart tahakkuk eder.'),
 (D,'karşılıklı fiyat pazarlığı yapmak','Pazarlıkta alıcı ile satıcı zıt yönde hamle yapar; iki taraflılık işin tarifindedir. Şart tahakkuk eder.')],
'IV': [
 (H,'yarık hâle girmek | yarma işini yaptırmak','Yarma bir fiildir; dördüncü bâb bu manada fiilin kendisini değil, ancak neticesine girişi (yarılmış hâle girmek) yahut işi başkasına yaptırmayı verir. Şart dolaylı tahakkuk eder.'),
 (H,'ekim mevsimine girmek','Sürme ve ekme mevsime bağlıdır; dördüncü bâb "ekim mevsimine girmek" gibi bir zamana girişi ifade edebilir, fiilin kendisini vermez. Şart dolaylıdır.'),
 (D,'yarık hâline girmek','Yarık, dışarıdan bir fâil bulunmaksızın husûl bulan bir hâldir; toprak kurur ve yarık hâline girer. Hâle giriş şartı doğrudan tahakkuk eder.'),
 (D,'kurtuluş hâline girmek | kurtuluşa erdirmek','Engeli aşan kurtuluş hâline girer; Kur\'ân bu kökü kırk yerde yalnız bu bâb ile kullanır. Geçişli okuma da (kurtuluşa erdirmek) mümkündür. Şart tahakkuk eder.'),
 (D,'bâkî hâle girmek | bâkî kılmak','Bâkî olmak bir hâldir; hâle girmek ve girdirmek kurulabilir. Şart tahakkuk eder.'),
 (D,'seher vaktine girmek','Dördüncü bâb bir zamana girişi de ifade eder ("sabaha girmek"); seher vaktine girmek bu cihete uyar. Şart tahakkuk eder.'),
 (H,'hileli hâle girmek','Hile bir fiildir, hâl değildir; bu bâb ancak hilekâr bir tavra girişi ifade edebilir. Şart dolaylıdır.'),
 (H,'artırma hâline girmek','Fiyat artırma bir hamledir; bâb ancak pazarlığın bir safhasına girişi ifade edebilir. Şart dolaylıdır.')],
'V': [
 (D,'yavaş yavaş yarılmak, yarıla yarıla açılmak','Sert bir cisim ısı değişiminden günler içinde yavaş yavaş açılır; fiil tedrîcîdir ve zamanla birikir. Şart tahakkuk eder. (Şakk kökü Kur\'ân\'da bu bâb ile üç yerde geçer.)'),
 (H,'çiftçiliğe soyunmak','Çiftçiliğe soyunmak (kendini işe vermek) mümkündür; lâkin sürme işinin tarifinde böyle bir soyunma yoktur. Şart dolaylıdır.'),
 (D,'yarıla yarıla açılmak (çatlağın büyümesi)','Çatlak zamanla genişler; oluş tedrîcîdir. Şart tahakkuk eder.'),
 (H,'kurtuluşa çabalamak, kurtulmuş gibi görünmek','Kurtuluş bir erişimdir ve kademelenmez; beşinci bâb ancak ona yönelik gayreti yahut kurtulmuş görünmeyi ifade edebilir. Şart dolaylıdır.'),
 (H,'kalıcı olmaya çalışmak','Bekâ gayretle değil sebeple sürer; beşinci bâb gayreti ifade eder, hâli ifade etmez. Şart dolaylıdır.'),
 (D,'sahura hazırlanmak, kendini sahura vermek','Sahur, gecenin sonunda adım adım hazırlanan bir iştir; tedrîc ve kendini işe verme şartı tahakkuk eder.'),
 (D,'hileye başvurmak, kendini hileye vermek','Hileye başvurmak bir seçimdir ve gayretle yürütülür; kendini işe verme şartı tahakkuk eder.'),
 (H,'fiyatı yavaş yavaş şişirmek','Bahş çoğu kez tek bir danışıklı hamledir; tedrîc bahşın tarifinde yoktur, yalnız bazı örneklerinde görülür. Şart dolaylıdır.')],
'VI': [
 (H,'birbirini yarmak | yarılmış gibi görünmek','Yarmanın karşılıklı yürütülmesi üçüncü bâbın sahasıdır; altıncı bâb bu manada ağırlıkla "yarılmış gibi görünmek"e gider. Şart zayıf tahakkuk eder.'),
 (H,'sürmede karşılıklı yarışmak','Sürmede karşılıklı müsabaka mümkündür, lâkin müsabaka üçüncü bâbın sahasıdır. Şart dolaylıdır.'),
 (H,'yarığı varmış gibi görünmek','Yarık dudaklı gibi görünmek (taklit) kurulabilir; lâkin taklidi yapan bir fâili bu sahnede kolayca tasavvur edemeyiz. Şart zayıftır.'),
 (D,'kendini kurtulmuş göstermek | birbirine kurtuluş dilemek','Kurtulmuş gibi davranmak ve birbirine kurtuluş dilemek, tezâhür ve karşılıklılık cihetlerinden kurulur. Şart tahakkuk eder.'),
 (H,'birbirinin bekâsını dilemek','Karşılıklı bekâ dileği mümkündür; kuruluş zayıftır.'),
 (D,'karşılıklı sahur yemek, birbirini sahura çağırmak','Komşular birbirini sahura kaldırır; karşılıklılık sahurun içtimâî âdetine yerleşiktir. Şart tahakkuk eder.'),
 (D,'birbirini hileyle aldatmak','İki taraf birbirini aldatabilir; simetri vardır. Şart tahakkuk eder.'),
 (D,'birbirinin fiyatını şişirmek','İki danışıklı taraf birbirinin fiyatını yükseltebilir; simetri vardır. Şart tahakkuk eder.')],
'VII': [
 (D,'kendiliğinden yarılmak','Kuruyan toprak fâil bulunmaksızın yarılır; fâil devre dışı kalmış, mef\'ûl özne konumuna geçmiştir (mutâvaa). Şart doğrudan tahakkuk eder.'),
 (H,'sürülmeye elverişli hâle gelmek','Yağmurla yumuşayan toprak "sürülüverir" hâle gelebilir; lâkin sürmek irâdî bir fiildir, fâil devre dışı kaldığında fiil değil elverişlilik kalır. Şart dolaylıdır.'),
 (D,'çatlağın kendiliğinden belirmesi','Çatlak hiçbir fâilin neticesi değil, bir oluştur; mutâvaa okuması mananın kendi yapısındadır. Şart tahakkuk eder.'),
 (H,'kendiliğinden kurtuluş hâline girmek','Dışarıdan hiçbir fiil bulunmaksızın kurtuluşa girmek ancak sınırlı kurulur; zîrâ kurtuluş umumiyetle engelin aşılması ile gelir. Şart dolaylıdır.'),
 (H,'kendiliğinden kalıcı olmak','Bekâ kendiliğinden olabilir, lâkin sebepsiz değildir; fâil devre dışı kaldığında sebep kalır. Şart dolaylıdır.'),
 (X,'—','Sahur irâdî bir yemedir; fâil devre dışı kalırsa yemek de kalmaz. Kendiliğinden sahur diye bir hâdise yoktur; şart tahakkuk etmez.'),
 (X,'—','Hile kasıt ister; fâil devre dışı kalırsa hile de kalmaz. Şart tahakkuk etmez.'),
 (X,'—','Danışıklı fiyat şişirme planlı bir hamledir; fâil devre dışı kalırsa hâdise piyasa hareketine döner, bahş olmaktan çıkar. Şart tahakkuk etmez.')],
'VIII': [
 (D,'kendi payına yarıp almak','Bir şeyi yarıp bir parçasını kendine ayırmak, yapanın lehine yapılan yarmadır; ittihâz şartı tahakkuk eder.'),
 (D,'kendi tarlasını sürmek, kendi hesabına ekmek','Kendi tarlasını sürüp kendi hesabına ekmek; şart tahakkuk eder.'),
 (H,'kendini çatlatmak','Kendini çatlatmak mümkündür, lâkin nâdir ve yapaydır. Şart zayıftır.'),
 (D,'kendi için kurtuluşu elde etmek','Bir kimse kendi adına kurtuluşu elde edebilir; şart tahakkuk eder.'),
 (H,'kendine kalıcılık kazandırmak','Kendine kalıcılık kazandırmak kurulabilir, lâkin dolaylıdır.'),
 (D,'kendine seher yemeği hazırlamak','Kendi hesabına sahur sofrası hazırlamak; şart tahakkuk eder.'),
 (D,'kendi çıkarına hile yapmak','Hile kendi menfaati için yapılır; bu bâbın vazifesi hilenin tarifine yakındır. Şart tahakkuk eder.'),
 (D,'kendi lehine fiyatı şişirmek','Danışıklı adam kendi tarafı lehine fiyatı yükseltir; şart tahakkuk eder.')],
'IX': [
 (X,'—','Yarma bir fiildir; kalıcı ayıp yahut renk hâli değildir. Şart tahakkuk etmez.'),
 (X,'—','Sürmek bir fiildir; ayıp yahut renk hâli değildir. Şart tahakkuk etmez.'),
 (D,'yarık dudaklı hâlini almak','Yarık dudak kalıcı bir ayıptır; ayıp hâline girme şartı doğrudan tahakkuk eder.'),
 (X,'—','Kurtuluş ne ayıptır ne renk; hâle girişini diğer bâblar ifade eder. Şart tahakkuk etmez.'),
 (X,'—','Bekâ ne ayıptır ne renk. Şart tahakkuk etmez.'),
 (X,'—','Sahur bir yemektir; ayıp yahut renk hâli değildir. Şart tahakkuk etmez.'),
 (H,'hileci hâlini almak','Hilekârlık huy olarak ayıp sayılabilir ve birinin bu hâle girmesi tasavvur edilebilir; lâkin bu fiilden değil huydan gelir. Şart dolaylıdır.'),
 (X,'—','Fiyat şişirme bir hamledir; ayıp yahut renk hâli değildir. Şart tahakkuk etmez.')],
'X': [
 (D,'yarılmasını istemek','Bir şeyin yarılması talep edilebilir; talep şartı tahakkuk eder.'),
 (D,'toprağın sürülmesini istemek','Toprağın sürülmesi talep edilebilir; şart tahakkuk eder.'),
 (H,'bir şeyi yarık bulmak, yarık saymak','Yarık hâli istenmez; lâkin bir şey yarık bulunabilir yahut yarık sayılabilir (onuncu bâbın ikinci vazifesi). Şart dolaylıdır.'),
 (D,'kurtuluş dilemek','Kurtuluş dilenebilir; Mekâyîs "isteflihî bi-emriki" (kendi işine bak, kurtuluşunu ara) misalini verir. Talep şartı tahakkuk eder.'),
 (D,'kalıcılık dilemek','Bekâ istenebilir; şart tahakkuk eder.'),
 (D,'sahur istemek','Seher yemeği istenebilir; şart tahakkuk eder.'),
 (H,'hileyi uygun saymak','Hile açıkça talep edilmez, gizli yürütülür; lâkin hileyi münasip bulmak mümkündür. Şart dolaylıdır.'),
 (H,'artırmayı istemek','Danışıklı artırma açıkça talep edilmez, gizli yürütülür. Şart dolaylıdır.')],
'XI': [(H,'iyiden iyiye yarık hâline girmek','Yarık bir ayıp hâli olduğundan şiddeti tasavvur edilebilir (tam yarık dudaklı kesilmek). Şart zayıf tahakkuk eder.')]+[(X,'—','Bu mana ayıp yahut renk hâli değildir; şiddet derecesi kurulamaz. Şart tahakkuk etmez.')]*7,
'XII': [(H,'iyiden iyiye yarık hâline girmek (şiddetli)','Yarık bir ayıp hâli olduğundan şiddeti tasavvur edilebilir; lâkin yeni mana katmaz. Şart zayıf tahakkuk eder.')]+[(X,'—','Bu mana ayıp yahut renk hâli değildir; şiddet derecesi kurulamaz. Şart tahakkuk etmez.')]*7,
'XIII': [(H,'iyiden iyiye yarık hâline girmek (azamî şiddet)','Yarık bir ayıp hâli olduğundan en üst şiddeti tasavvur edilebilir; lâkin yeni mana katmaz. Şart zayıf tahakkuk eder.')]+[(X,'—','Bu mana ayıp yahut renk hâli değildir; şiddet derecesi kurulamaz. Şart tahakkuk etmez.')]*7,
}
LAZIM = {'V','VI','VII','IX','XI','XII','XIII'}

# ---- SÜLÂSÎ VE ÖTEKİ VAZİFELER: (hüküm, okuma, gerekçe) × 8 mana --------------
G = {
'fail': [
 (D,'yaran','Fiilin öznesi, toprağı demirle yaran kimsedir; özne âşikârdır.'),
 (D,'çiftçi, ekinci','Özne, yarılan toprağa tohum atan çiftçidir. Fellâh (mübalağa) aynı kimseyi daimî meslek sahibi olarak adlandırır; fâil ise işin başındaki hâlini.'),
 (D,'yarık hâlinde bulunan','Hâlin taşıyıcısı (çatlamış toprak, çatlamış dudak) özne mevkiindedir; irâdî fâil yoktur, lâkin "bâkî", "sâkin" gibi durumsal fâiller de aynı kalıpla kurulur.'),
 (D,'kurtulan','Özne, engeli aşıp öte yana varan kurtulandır; Kur\'ân\'daki müflih bu özneyi adlandırır.'),
 (D,'bâkî kalan','Özne, geçişten sonra yok olmayan ve kalandır; "bâkî" zaten durumsal bir fâildir.'),
 (D,'sahur yiyen','Özne, şafaktan evvel kalkıp yemek yiyen oruçludur.'),
 (D,'hileci','Özne, hileyi kuran ve aldatan kimsedir; mef\'ûl ayrı bir kimsedir.'),
 (D,'fiyatı şişiren danışıklı alıcı','Özne, satıcı ile danışıklı olup fiyatı yükselten kimsedir; hakîkî alıcıdan ayrı bir roldür.')],
'meful': [
 (D,'yarılan şey','Mef\'ûl, yarılan topraktır (karık); fiil bir nesneye geçer.'),
 (D,'sürülen toprak','Mef\'ûl, sürülen tarlanın toprağıdır.'),
 (X,'—','Yarık bir fiil değil hâldir; üzerine fiil geçen bir mef\'ûl yoktur. Yarığı taşıyan nesne mef\'ûl değil, hâlin taşıyıcısıdır. Şart tahakkuk etmez.'),
 (X,'—','Sülâsîde kurtuluş lâzım bir hâldir: "kurtuluşa eren" vardır, "kurtuluşa erdirilen" yoktur. Mef\'ûl ancak geçişli kılan bâblarla (II, IV) doğar. Şart tahakkuk etmez.'),
 (X,'—','Bekâ da lâzımdır; "bâkî kılınan" ancak ikinci yahut dördüncü bâb ile çıkar. Şart tahakkuk etmez.'),
 (D,'yenen sahur','Mef\'ûl, yenen sahur yemeğidir.'),
 (D,'hileye uğrayan','Mef\'ûl, aldatılan kimsedir.'),
 (D,'fiyatı şişirilen mal','Mef\'ûl, fiyatı yükseltilen maldır.')],
'mekan': [
 (D,'yarılan yer','Hâdise, saban demirinin yarıp geçtiği mahalde (tarla, kaya) vukû bulur.'),
 (D,'tarla','Hâdise, sürülüp ekilen tarlada vukû bulur.'),
 (D,'yarığın bulunduğu yer','Hâl muayyen bir uzuvda yahut yüzeyde (dudak, toprak parçası) bulunur; mahal, hâlin taşıyıcısı ile örtüşür.'),
 (D,'kurtuluşa erilen yer','Kurtuluşa erilen mahal, engelin öte yanıdır. Cebel, Lisân\'dan "cennet ehline müflihûn denmesi, ebedî bekâya kavuştukları içindir" diye nakleder; yani kurtuluşa bir yurt tasavvur edilmiştir.'),
 (D,'bekâ yurdu','Bekânın yurdu (dâr-ı bekâ): kalma bir mahalde vukû bulur.'),
 (D,'sahur vakti','Sahur seher vaktine bağlıdır; mekân ve zaman kalıbı zamanı da kapsar ve sahur, zamana en sıkı bağlı yemektir.'),
 (H,'hile sahnesi','Hile bir sahnede kurulur, lâkin mahal mananın özünü taşımaz; hileyi ayıran kimin kimi aldattığıdır, mahal değil. Şart dolaylıdır.'),
 (D,'pazar yeri','Danışıklı artırma ancak bir pazarda yahut artırma salonunda vukû bulur.')],
'alet': [
 (D,'yarma aleti (saban demiri)','Yarma bir vasıta ile yapılır: saban demiri. "Demir demir ile yarılır" darb-ı meseli (Mekâyîs, Kamus, Zemahşerî) yaran şeyin bir vasıta olduğunu açıkça söyler.'),
 (D,'saban','Sürme bir saban ile yapılır.'),
 (H,'yarığı doğuran sebep','Yarığı doğuran şey (kuruluk, soğuk) bir sebeptir, vasıta değildir; fâilin elinde tuttuğu bir şey olmadığından şart ancak yarım tahakkuk eder.'),
 (D,'kurtuluşun anahtarı, vesilesi','Kurtuluşa vesile olan şey, geçişi açan bir anahtar gibidir; yarma aletinin mecâzî bir uzantısıdır.'),
 (D,'kalıcı kılan vasıta','Bekâyı temin eden sebep bir vasıta vazifesi görür; orucun gücü sahur ile bâkî kalır.'),
 (H,'sahur sofrası, kabı','Sahurda kap ve sofra vasıtadır, lâkin sahuru sahur kılan vasıta değil vakit ve niyettir; vasıta ikincildir. Şart dolaylıdır.'),
 (D,'hile aracı','Hile, sahte belge, tuzak yahut yalan gibi bir vasıta ile kurulur.'),
 (H,'yapay talep (danışıklı kişi)','Yapay talebi taşıyan danışıklı kimse vasıta gibi kullanılır; lâkin kişi olduğu için vasıtadan ziyade fâile yaklaşır. Şart dolaylıdır.')],
'merre': [
 (D,'bir defalık yarma','Saban demirinin bir inişi tek bir darbedir; hâdise sınırlı ve tekildir.'),
 (D,'bir defalık sürüm','Tarlayı bir kere sürmek bir turdur; mevsimde birkaç tur yapılır ve her biri sayılabilir.'),
 (H,'çatlağın bir anda belirişi','Yarık bir hâldir; merre ancak çatlağın belirdiği ânı tutar, hâlin kendisini tutmaz. Şart dolaylıdır.'),
 (D,'bir defalık kurtuluş','Kurtuluş, engelin aşıldığı tek bir ânda husûl bulur; sınırlı ve tekildir.'),
 (X,'—','Bekâ sürekli bir hâldir; "bir defa bâkî kalmak" kelimenin kendi manasıyla çelişir, zîrâ süreklilik tekillik ile bağdaşmaz. Şart tahakkuk etmez.'),
 (D,'bir öğün sahur','Bir gecenin sahuru bir öğündür; tekil ve sayılabilir.'),
 (D,'bir hile','Tek bir hile hamlesi tekil bir hâdisedir.'),
 (D,'bir artırma hamlesi','Bir danışıklı bağırış tekil bir hamledir.')],
'heyet': [
 (D,'yarma biçimi | yarılmış pâre, yarık','Yarma birden çok tarzda yapılabilir (derin, sığ, eğri); geriye kalan yarık da bir görünüş olarak "yarılmış pâre" manasını verir. İki okuma da mümkündür.'),
 (D,'sürme biçimi | karık','Sürme muhtelif tarzlarda yapılır; geriye kalan karık da bir görünüştür.'),
 (D,'çatlağın görünüşü','Çatlağın görünüşü (ince, yıldız biçimli, uzun) ayırt edilebilir.'),
 (H,'kurtuluşun hâli','Kurtuluşun tarzı ancak hâlin tarzı olarak anlaşılır; ayırıcı mana azdır. Şart dolaylıdır.'),
 (H,'kalıcılığın hâli','Devam eden bir hâlin ayrı bir tarzı kayda değer bir fark doğurmaz. Şart dolaylıdır.'),
 (H,'sahurun yenişi','Sahurun yenişi (aceleyle, bol) ayırt edilebilir, lâkin sahuru diğer yemeklerden ayıracak bir tarz yoktur. Şart dolaylıdır.'),
 (D,'hilenin kuruluş tarzı','Hile muhtelif kuruluş tarzlarıyla ayırt edilir (sahte belge, yalan).'),
 (D,'şişirme biçimi','Fiyat şişirmenin tarzı (kimin hangi sırayla bağırdığı) farklılaşır.')],
'tafdil': [
 (D,'daha çok yaran, daha yarık','Yarma derece kabul eder (daha derin, daha geniş).'),
 (D,'en usta çiftçi','Çiftçilikte maharet derecelendirilir (daha usta).'),
 (D,'daha yarık | yarık dudaklı','İki mana vardır: "daha yarık" (derece) ve "yarık dudaklı" (ayıp). Kalıp kusurlu uzuv adlarını da kurar; yarık dudak eksik bir uzuvdur.'),
 (D,'daha çok kurtulan','Kurtuluş derecelendirilebilir (daha tam, daha geniş).'),
 (D,'daha kalıcı','Kalıcılık müddetle derecelendirilir (daha uzun süren).'),
 (H,'daha çok sahur yiyen','Sahurda derece kurulur (daha bol), lâkin bu sahuru kayda değer biçimde derecelendiren bir ölçü değildir. Şart dolaylıdır.'),
 (D,'daha hilekâr','Hile derecelendirilir (daha kurnaz).'),
 (D,'daha çok şişiren','Şişirme derecelendirilir (daha çok yükselten).')],
'tasgir': [
 (D,'küçük yarık','Yarık küçültülebilir bir ölçüye sahiptir (ince çatlak).'),
 (D,'küçük tarla, genç çiftçi','Tarla ve çiftçi ölçeklenebilir (küçük tarla, yeni başlayan çiftçi).'),
 (D,'ince çatlak','Çatlak ölçeklenebilir (kıl gibi çatlak).'),
 (H,'küçük kurtuluş; özel ad','Kurtuluşun küçültmesi ya sevgi ya özel ad olarak mana kazanır (Kamus\'ta Fulayh); ölçekli bir küçüklük olarak zayıftır.'),
 (H,'kısa süreli kalıcılık','Bekâ müddet vurgusu taşıdığından "kısa süreli bekâ" kendi içinde gerilim taşır; ancak sevgi yahut özel ad olarak kurulur.'),
 (D,'küçük sahur','Sahur ölçeklenebilir (bir lokma).'),
 (D,'küçük hile','Hile ölçeklenebilir (küçük oyun).'),
 (D,'küçük artırma','Artırma ölçeklenebilir (küçük fark).')],
'mimi': [
 (D,'yarma işi | yarma yeri','Yarma hem bir fiildir hem bir mahalde yapılır; iki mana da kurulur.'),
 (D,'ekim işi | ekim yeri','Ekim hem fiildir hem bir mahalde yapılır.'),
 (H,'yarık hâli | yarığın yeri','Yarığın bir fiili yoktur; mahal kısmı kurulur, fiil adı kısmı zorlamadır. Şart dolaylıdır.'),
 (H,'kurtuluşa erme | kurtuluş yeri','Kurtuluş fiil değil hâldir; mahal kısmı vardır, fiil adı dolaylıdır. Şart dolaylıdır.'),
 (H,'kalma | bekâ yurdu','Bekâ fiil değildir; mahal kısmı (yurt) kurulur, fiil kısmı kurulmaz. Şart dolaylıdır.'),
 (D,'sahur yeme | sahur vakti','Sahur yeme fiilidir ve vakti vardır.'),
 (D,'hile yapma | hile yeri','Hile hem fiildir hem bir sahnede yapılır.'),
 (D,'artırma işi | pazar','Artırma hem fiildir hem pazarda yapılır.')],
'sifat': [
 (D,'yarılmış, yarık','Yarmadan sonra mef\'ûlde kalan kalıcı sıfat "yarık"tır.'),
 (H,'sürülmüş, ekilmiş','Sürülmüş tarla geçici bir hâldir (mevsim değişince ekilir); kalıcılığı sınırlıdır. Şart dolaylıdır.'),
 (D,'yarığı olan, çatlak','Yarığı olan nesne için kalıcı bir sıfattır.'),
 (D,'kurtuluşa ermiş','Kurtulanın kalıcı vasfıdır.'),
 (D,'bâkî','Bâkî olmak zaten bir sıfattır.'),
 (X,'—','Sahur bir fiildir ve yiyenin üzerinde kalıcı bir sıfat bırakmaz. Şart tahakkuk etmez.'),
 (H,'hileli, hilekâr','Hile huy hâline gelebilir; lâkin bu fiilden değil huydan çıkar. Şart dolaylıdır.'),
 (H,'şişirilmiş','Şişirilmiş fiyat muamelenin neticesinde kalır, lâkin mal için kalıcı bir sıfat olmaz. Şart dolaylıdır.')],
'mubalaga': [
 (D,'çok yaran','Yarmayı çok ve sürekli yapan (işçi, kazıcı) kurulur.'),
 (D,'işi meslek edinmiş çiftçi (fellâh)','Sürüp ekmeyi geçim edinen çiftçi; fiil mevsimler boyunca tekrar eder ve meslek hâline gelir.'),
 (H,'çok çatlak','İş yapan fâil yoktur; "çok çatlak" ancak derece olarak kurulur. Şart dolaylıdır.'),
 (H,'çok kurtulan','Defalarca kurtulan tasavvur edilebilir, lâkin zorlamadır. Şart dolaylıdır.'),
 (X,'—','Bekâda fiil ve fâil yoktur; yoğunluk ifade eden kalıp fiile bağlıdır. Şart tahakkuk etmez.'),
 (H,'çok sahur yiyen','Sahur yılda bir ay yenir; meslek yahut sürekli fiil olmaz. Şart dolaylıdır.'),
 (D,'çok hileci','Hile âdet olarak kurulabilir (çok hileci).'),
 (D,'çok şişiren','Danışıklı artırma bir meslek olarak kurulabilir.')],
'mensub': [
 (D,'yarmaya ait','Yarmayla ilgili alet ve işler "yarmaya ait" olarak adlandırılır.'),
 (D,'çiftçiliğe ait','Çiftçilikle ilgili şeyler; günlük dilde zaten fellâh üzerinden nisbet kurulur.'),
 (D,'yarığa ait','Yarıkla ilgili şeyler.'),
 (D,'kurtuluşa ait','Kurtuluşla ilgili şeyler (felâhî).'),
 (D,'bekâya ait','Bekâyla ilgili şeyler.'),
 (D,'sahura ait','Sahurla ilgili şeyler.'),
 (D,'hileye ait','Hileyle ilgili şeyler.'),
 (D,'bahşa ait','Bahşla ilgili şeyler.')],
'sinai': [
 (H,'yarıklık','Yarmanın soyut adı "yarma"nın kendisidir; "yarıklık" yarığın hâline gider, yarmaya değil. Şart dolaylıdır.'),
 (D,'çiftçilik','Çiftçi olma hâlidir; filâhatın soyut karşılığıdır.'),
 (D,'yarıklık','Hâlin soyut adıdır; kusurun adıdır.'),
 (D,'kurtulmuşluk','Kurtulmuş olma hâlidir.'),
 (D,'bâkîlik','Kalıcı olma hâlidir.'),
 (H,'sahurluk','Sahurun kendisi yeterli addır; soyut bir sıfata dönüşmez. Şart dolaylıdır.'),
 (D,'hilekârlık','Hilekârlık huy olarak soyutlanır.'),
 (H,'bahşçılık','Bahşçılık, bahş yapanın sıfatı olarak kurulur; mana bahş yapana bağlıdır. Şart dolaylıdır.')],
'ismasdar': [
 (D,'yarık, karık (yarma işinin mahsulü)','Yarma işinin bıraktığı mahsul yarık yahut karıktır; işin kendisi ile mahsulü ayrı adlandırılabilir.'),
 (D,'ekin, mahsul','Ekimin mahsulü ekindir.'),
 (H,'yarık hâli','Yarık zaten hâlin kendisidir; işten ayrı bir mahsul yoktur, ikinci bir mana çıkmaz. Şart dolaylıdır.'),
 (D,'selâmet, rahat (kurtuluşun mahsulü)','Kurtuluşun ardında kalan nimet (selâmet, rahat) mahsul olarak adlandırılabilir.'),
 (D,'bakiye, kalıntı','Bekânın mahsulü geride kalandır (bakiye).'),
 (D,'sahur yemeği','Fiil adından yemeğin kendisine geçiştir: Mekâyîs\'in "felâh = sahur yemeği" dediği tam budur.'),
 (D,'aldatılmış durum, kazanç','Hilenin mahsulü aldatılmış durum yahut kazançtır.'),
 (D,'şişirilmiş fiyat','Bahşın mahsulü şişirilmiş fiyattır.')],
'ismcins': [
 (D,'yarık türü, yarıklar takımı','Yarıkların toplu adıdır (yarık türü).'),
 (D,'çiftçi sınıfı, ekili tarlalar','Çiftçilerin yahut tarlaların topluluğudur.'),
 (D,'çatlaklar topluluğu','Çatlakların toplu adıdır.'),
 (H,'kurtulanlar topluluğu','Kurtuluş sayılan bir şey değildir; ancak kurtulanlar kümesi olarak toplu ad kurulur. Şart dolaylıdır.'),
 (H,'bâkîler','Bekâ sayılan bir şey değildir; ancak bâkîler kümesi olarak kurulur. Şart dolaylıdır.'),
 (D,'seher yemekleri türü','Sahur yemeklerinin türüdür.'),
 (D,'hile türü','Hile çeşitleridir.'),
 (D,'bahş türü','Bahş çeşitleridir.')],
'cem': [
 (D,'yarıklar, yarma işleri','Yarıklar ayrı ayrı sayılır.'),
 (D,'çiftçiler, tarlalar','Çiftçiler ve tarlalar sayılır.'),
 (D,'çatlaklar','Çatlaklar sayılır.'),
 (H,'kurtuluşlar','Kurtuluş hâl adıdır; ayrı ayrı hâdiseler kabul edilirse çoğul kurulur. Şart dolaylıdır.'),
 (H,'bekâlar','Bekâ hâl adıdır; ancak ayrı ayrı kalıcılıklar olarak kurulur. Şart dolaylıdır.'),
 (D,'sahurlar','Her gece ayrı bir sahurdur; ramazanda sayılır.'),
 (D,'hileler','Hileler tek tek sayılır.'),
 (D,'bahşlar','Bahş hamleleri sayılır.')],
'masdar_I': [
 (D,'yarma','Yarma işinin adıdır.'),
 (D,'toprağı sürüp ekme','Sürüp ekme işinin adıdır.'),
 (D,'yarık hâlinde bulunma','Yarık hâlinin adıdır.'),
 (D,'kurtuluşa erme','Erilen hâlin adıdır (felâh).'),
 (D,'kalıcılık','Kalma hâlinin adıdır (bekâ).'),
 (D,'seher yemeği yeme','Seher yemeği yeme işinin adıdır.'),
 (D,'hile yapma','Hile yapma işinin adıdır (mekr).'),
 (D,'pazarlıkta yapay fiyat artırma','Pazarlıkta yapay artırmanın adıdır (bahş).')],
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
                return (X,'—','Bu bâb lâzımdır: işin üzerine geçtiği ayrı bir hasta yoktur; hasta özneyle aynı kişi ya da şeydir. '+why)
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

HUCRE = {}
_hp = Y.KOK_MADDELERI / (K + '_hucre_metinleri.jsonl')
if _hp.exists():
    for _l in _hp.read_text(encoding='utf-8').splitlines():
        if _l.strip():
            _j = json.loads(_l)
            HUCRE[(_j['g'], _j['mi'])] = _j
RED = []
def denetle(g, mi, j):
    n = len(j['metin'].split())
    if n < 160: RED.append((g, mi, 'kısa: %d kelime' % n))
    if j['v'] == X and re.search(r'tahakkuk eder|tahakkuk ediyor|mümkündür', j['metin']): RED.append((g, mi, 'işaret boş, metin tahakkuk diyor'))
    if j['v'] == D and re.search(r'tahakkuk etmez|mümkün değildir', j['metin']): RED.append((g, mi, 'işaret dolu, metin tahakkuk etmez diyor'))
    for yas in ('hasta', 'yeen', 'çabalaan', 'dileen', 'şu işe uğrayan', 'bir defalık:', 'yeri veya vakti', 'devre dışı', 'sürülüverir'):
        if yas in j['metin']: RED.append((g, mi, 'yasak ibare: ' + yas))

cnt = [collections.Counter() for _ in range(NM)]
multi = [0]*NM
out = []
for g, rs in groups.items():
    gcells = []
    for mi in range(NM):
        c = cell_for(g, mi)
        j = HUCRE.get((g, mi))
        if j:
            denetle(g, mi, j)
            c = (j['v'], c[1], c[2])
        gcells.append(c)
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
.dim{opacity:.18}.cd{font-weight:400;font-size:12px;color:var(--mu);margin-top:6px;line-height:1.45}
.ft td{background:var(--hd);font-weight:700}
.leg span{margin-right:14px}
.sah{font-size:13px;max-width:900px;margin:4px 0}
details summary{cursor:pointer;font-size:13px}details p.t{font-size:13.5px;line-height:1.6;margin:8px 0;text-align:justify}
.q{font-size:11.5px;font-weight:700;color:var(--h);margin:6px 0 1px}
.blk{margin:8px 0}.blk .q{font-size:14px}
"""
js = """
document.querySelectorAll('tr.g').forEach(function(tr){tr.addEventListener('click',function(){tr.parentNode.classList.toggle('o')})});
function setAll(o){document.querySelectorAll('tbody.gb').forEach(function(t){t.classList.toggle('o',o)})}
document.getElementById('ac').onclick=function(){setAll(true)};document.getElementById('kp').onclick=function(){setAll(false)};
function filt(){var on={};document.querySelectorAll('.fl').forEach(function(c){on[c.value]=c.checked});
document.querySelectorAll('td.c').forEach(function(td){td.classList.toggle('dim',!on[td.dataset.v])})}
document.querySelectorAll('.fl').forEach(function(c){c.onchange=filt});
"""
parts = ['<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>فلح müştak cetveli</title><style>%s</style><body><div class="wrap">' % css]
def Q(t): return '<div class="q">%s</div>' % E(t)
def BLK(q, a): return '<div class="blk">%s<p class="s">%s</p></div>' % (Q(q), E(a))
parts.append('<h1>فلح kökünden türeyen kalıplar kökün sekiz manasında mümkün müdür?</h1>')
parts.append(BLK('Bu cetvel neyi gösterir?', 'Cetvel, فلح kökünden türeyen %d biçimin (%d kalıp grubunun) kökün sekiz manasından her birinde mümkün olup olmadığını gösterir; satırda kalıp, sütunda mana yer alır.' % (len(rows), len(out))))
parts.append(BLK('Hücredeki işaret neye göre konur?', 'İşaret, satırın başında yazılı şartın o manada tahakkuk edip etmediğine göre konur; hüküm yalnız aklîdir, tanık ve işitilmişlik hüküm sebebi sayılmamıştır.'))
parts.append(BLK('Bir grubun satırına tıklanınca ne olur?', 'Grubun içindeki biçimler açılır; cetvelde toplam %d biçim vardır.' % len(rows)))
parts.append(BLK('Aynı vazifenin muhtelif şekilleri neden aynı hükmü alır?', 'Fa’l, fi’l, fu’l gibi şekiller bu kökte ayrı bir mana ayrımı doğurmaz.'))
parts.append(BLK('Tesniye, müennes ve cem’ biçimlerinde hüküm ne zaman yarım daireye iner?', 'Mana, sayılan bir şey değil de bir hâl ise iner.'))
parts.append('<div class="tools leg">' + Q('İşaretler ne anlama gelir?') + '<span><i class="dot d"></i> şart tahakkuk ediyor</span><span><i class="dot h"></i> şart dolaylı yahut zayıf tahakkuk ediyor</span><span><i class="dot x"></i> şart tahakkuk etmiyor</span><button id="ac">Hepsini aç</button><button id="kp">Hepsini kapat</button><label><input type="checkbox" class="fl" value="d" checked> <i class="dot d"></i></label><label><input type="checkbox" class="fl" value="h" checked> <i class="dot h"></i></label><label><input type="checkbox" class="fl" value="x" checked> <i class="dot x"></i></label></div>')
parts.append('<div class="tw"><table><thead><tr><th>Kalıp</th><th>Arapça</th><th>Okunuş</th>')
for M in MANA:
    parts.append('<th>%s<small>%s</small><small>%s</small></th>' % (E(M['ad']), E('Bu mana hangi sahnede görülür?'), E(M['sahne'])))
parts.append('</tr></thead>')
for g, gcells, members in out:
    kd, bb = kind_of(g)
    sart = (COND_BAB[bb] + ' ' + COND_BABVAZ[kd]) if bb else COND[kd]
    cond = Q('«%s» kalıbının şartı nedir?' % g) + '<div class="cd">%s</div>' % E(sart)
    parts.append('<tbody class="gb"><tr class="g"><td class="n" colspan="3">%s <span style="color:var(--mu);font-weight:400">(%d biçim)</span>%s</td>' % (E(g), len(members), cond))
    for mi, c in enumerate(gcells):
        j = HUCRE.get((g, mi))
        h = '<td class="c" data-v="%s"><div class="v"><i class="dot %s"></i></div>' % (cls[c[0]], cls[c[0]])
        if j:
            ps = [x for x in j['metin'].split('\n') if x.strip()]
            ilk = ps[0]
            ozet = ilk if len(ilk) <= 130 else ilk[:130].rsplit(' ', 1)[0] + ' …'
            h += '<details><summary>%s</summary>%s</details>' % (E(ozet), ''.join('<p class="t">%s</p>' % E(x) for x in ps))
        else:
            h += '<div class="w">yazılmadı</div>'
        parts.append(h + '</td>')
    parts.append('</tr>')
    for r, cs in members:
        parts.append('<tr class="m"><td>%s</td><td class="ar">%s</td><td>%s</td>' % (E(r['ad']), E(r['ar']), E(r['lat'])))
        for c in cs:
            parts.append('<td class="c" data-v="%s"><span class="v"><i class="dot %s"></i></span></td>' % (cls[c[0]], cls[c[0]]))
        parts.append('</tr>')
    parts.append('</tbody>')
parts.append('<tfoot><tr class="ft"><td colspan="3">%s%d biçimden kaçı hangi hükmü almıştır?</td>' % (Q('Bu mana için kaç biçim hangi hükmü almıştır?'), len(rows)))
for mi in range(NM):
    parts.append('<td><i class="dot d"></i> %d · <i class="dot h"></i> %d · <i class="dot x"></i> %d<br><span style="font-weight:400;color:var(--mu)">çok manalı grup: %d</span></td>' % (cnt[mi][D], cnt[mi][H], cnt[mi][X], multi[mi]))
parts.append('</tr></tfoot></table></div></div><script>%s</script></body></html>' % js)
outp = Y.KOK_MADDELERI / (K + '_mustak_tablosu.html')
outp.write_text(''.join(parts), encoding='utf-8')
print(len(rows), len(out), [dict(c) for c in cnt], multi)
print('yazılan hücre:', len(HUCRE), '/', len(out)*NM, '| reddedilen:', len(RED))
for r in RED: print('RED', r)
assert not RED
