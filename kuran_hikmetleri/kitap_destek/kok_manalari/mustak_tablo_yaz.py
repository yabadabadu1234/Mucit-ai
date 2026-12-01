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

# ---- LİSANS ŞARTLARI: her satırın başında bir defa yazılır ------------------
COND_BAB = {
 'II':  'II. bâb şartı: olay çoğullanabilmeli (kısımlara bölünebilir, yinelenebilir ya da birden çok yere veya hastaya dağıtılabilir); ya da lâzım bir hâl, başkasına yaşatılabilmeli (nedensellendirme).',
 'III': 'III. bâb şartı: iki katılımcı işi birbirine karşı ya da birlikte yürütebilmeli (karşılıklılık, ortaklık).',
 'IV':  'IV. bâb şartı: mana bir hâle girişi ya da girdirmeyi anlatabilmeli.',
 'V':   'V. bâb şartı: olay kademeli ya da çabayla gerçekleşebilmeli; kendini işe vermek anlaşılabilmeli.',
 'VI':  'VI. bâb şartı: karşılıklılık ya da yapar görünme anlaşılabilmeli.',
 'VII': 'VII. bâb şartı: olay faili bastırılarak kendiliğinden gerçekleşebilmeli (antikausatif).',
 'VIII':'VIII. bâb şartı: olay, yapanın kendi lehine ya da kendi payına yapılabilmeli (refleksif-benefaktif).',
 'IX':  'IX. bâb şartı: mana ayıp ya da renk gibi kalıcı bir hâle girişi anlatabilmeli.',
 'X':   'X. bâb şartı: mana istenebilmeli (talep) ya da bir şeyi öyle bulmak ve saymak anlaşılabilmeli.',
 'XI':  'XI. bâb şartı: IX. bâbın anlattığı ayıp ya da renk hâlinin şiddeti düşünülebilmeli.',
 'XII': 'XII. bâb şartı: IX. bâbın anlattığı ayıp ya da renk hâlinin şiddeti düşünülebilmeli.',
 'XIII':'XIII. bâb şartı: IX. bâbın anlattığı ayıp ya da renk hâlinin şiddeti düşünülebilmeli.',
}
COND_BABVAZ = {
 'masdar_bab': 'Vazife şartı: bâbın anlattığı iş bir ad olarak tutulabilmeli.',
 'merre_bab':  'Vazife şartı: bâbın anlattığı iş bir defa yapılan, sayılabilir bir birim olabilmeli.',
 'fail_bab':   'Vazife şartı: bâbın anlattığı işi yapan bir özne bulunmalı.',
 'meful_bab':  'Vazife şartı: bâbın anlattığı iş, kendi dışındaki bir hastaya geçmeli.',
 'mekan_bab':  'Vazife şartı: bâbın anlattığı iş bir yerde ya da vakitte cereyan etmeli.',
}
COND = {
 'masdar_I': 'Şart: mana bir eylem adı ya da hâl adı olabilmeli. (Bu grubun 29 şekli bu kökte ayrı bir mana ayrımı üretmiyor; hepsi aynı hükmü alır.)',
 'fail':     'Şart: işin bir öznesi bulunmalı (yapan ya da hâlin taşıyıcısı).',
 'meful':    'Şart: eylem kendi dışındaki bir hastaya geçmeli (geçişlilik).',
 'mekan':    'Şart: olay belli bir yerde ya da vakitte cereyan etmeli.',
 'alet':     'Şart: olay bir vasıtayla gerçekleşmeli.',
 'merre':    'Şart: olay bir defa yapılıp biten, sayılabilir, sınırlı bir birim olmalı.',
 'heyet':    'Şart: olayın birden çok yapılış biçimi ya da bir görünüşü bulunmalı.',
 'tafdil':   'Şart: mana derece kabul etmeli; ayıp bildiriyorsa nesnede kalıcı bir kusur olmalı.',
 'tasgir':   'Şart: mana küçültülebilir bir ölçeğe sahip olmalı (ya da sevgi ve özel ad için uygun olmalı).',
 'mimi':     'Şart: mana hem bir eylem adı hem bir yer verebilmeli.',
 'sifat':    'Şart: mana öznenin kalıcı bir niteliği olabilmeli.',
 'mubalaga': 'Şart: mana, öznenin işi çok ya da sürekli yapması olarak kurulabilmeli.',
 'mensub':   'Şart: yok; nisbet her isme gelir. Sınır mananın kendisinde değil, bağın ne olduğunda aranır.',
 'sinai':    'Şart: mana soyut bir nitelik adına dönüşebilmeli.',
 'ismasdar': 'Şart: eylem iki ad alabilmeli: işin kendisi ve işin bıraktığı ürün.',
 'ismcins':  'Şart: mana bir tür ya da birey kümesi oluşturabilmeli.',
 'cem':      'Şart: mananın sayılabilir bireyleri bulunmalı.',
}

# ---- BÂBLAR: (hüküm, fiil, gerekçe) -------------------------------------
BAB = {
'II': [
 (D,'iyice, çok yerde yarmak','Yarmanın hastası uzamlıdır (tarla, kaya); her darbe onun bir kısmını yarar ve işin başka bölgelerde yinelenmesi gerekir. Olay bölünebilir ve dağıtılabilir; çoğullama şartı sağlanır.'),
 (D,'tarlayı baştan başa sürmek','Tarla parçalara, sürme ardışık turlara bölünür; işin kapsamı tarla büyüdükçe genişler. Çoğullama şartı sağlanır.'),
 (D,'çatlatmak, yarık hâline getirmek','Yarık lâzım bir hâldir, ama onu doğuran sebepler vardır (kuruluk, soğuk, güneş) ve bir şeyi bu hâle sokan sebep fâil gibi anlatılabilir. Nedensellendirme kolundan sağlanır; çoğullama bu manada aranmaz.'),
 (D,'kurtuluşa erdirmek, kurtarmak','Kurtuluş lâzım bir hâldir ve hasta almaz; fakat bir başkası, engelin ötesine geçişi sağlayarak birini kurtuluşa erdirebilir. Nedensellendirme kolundan sağlanır.'),
 (D,'bâkî kılmak','Bekâ lâzım bir hâldir; bir şeyi bâkî kılan bir fâil düşünülebilir. Nedensellendirme kolundan sağlanır.'),
 (H,'sahura kaldırmak, sahur yedirmek','Başkasını sahura kaldıran ve yedirenin eylemi nedensellendirme sayılır; ama bir öğünün çoğullanması anlamlı değildir. Şart yalnız nedensellendirme kolundan sağlanır ve bu kol sahura özgü bir şey söylemediği için dolaylıdır.'),
 (D,'hileyi çoğaltmak, iyiden iyiye hile yapmak','Hile, ardışık hamlelerle derinleştirilebilir (oyun üstüne oyun); olay yinelenebilir, çoğullama sağlanır.'),
 (D,'fiyatı iyice şişirmek','Fiyat artırma, basamak basamak yükselen bir hamle dizisidir; olay bölünür ve yinelenir, çoğullama sağlanır.')],
'III': [
 (D,'iki taraftan yarıp ortada buluşmak | birbirini yarıp koparmak | karşılıklı kesişip bölüşmek','Yarma iki katılımcı tarafından karşı uçlardan yürütülebilir (tünel); iki taraf birbirine karşı da uygulayabilir (aralarındaki bağı yarıp koparmak); ya da hasta iki tarafın payına ayrılabilir. Üç okuma da karşılıklılık şartını sağlar.'),
 (D,'aynı tarlayı iki uçtan sürüp birleşmek','İki çiftçi aynı tarlayı iki uçtan sürüp ortada birleşebilir ya da sürmede yarışabilir; karşılıklılık sağlanır.'),
 (H,'iki yarığın birbirine doğru ilerleyip birleşmesi','İki çatlak birbirine yaklaşıp birleşebilir; fakat çatlak irade taşımadığından karşı taraf rolünü bilinçli yüklenmez. Şart görünüşte sağlanır, öz olarak sağlanmaz.'),
 (D,'kurtuluşta yarışmak | birbirini kurtarmak','Kurtuluş yarışa dönüşebilir: "bugün üstün gelen felâh bulmuştur" (20:64) cümlesinde iki taraf vardır ve biri öbürünü geçer. İki kişi birbirini de kurtarabilir. Karşılıklılık sağlanır.'),
 (H,'birbirinin kalıcılığına çalışmak','Birbirinin bekâsına iki taraf çalışabilir; fakat bekâ bir hâl olduğundan karşılıklılık hâlin kendisine değil, ona yönelen çabaya uygulanır. Dolaylı sağlanır.'),
 (D,'birlikte sahur yemek','Sofrada birkaç kişi birlikte sahur yer; rol değişimi olmasa da eşzamanlı yürütme (ortaklık) şartın zayıf biçimidir. Sağlanır.'),
 (D,'karşılıklı hile yapmak','İki taraf da diğerine hile yapabilir; katılımcıların rolleri simetriktir. Sağlanır.'),
 (D,'karşılıklı fiyat pazarlığı yapmak','Pazarlıkta alıcı ve satıcı karşıt yönde hamle yapar; iki taraflılık işin tanımındandır. Sağlanır.')],
'IV': [
 (H,'yarık hâle girmek | yarma işini yaptırmak','Yarma bir eylemdir; IV. bâb bu manada eylemin kendisini değil, ancak sonucuna girişi (yarılmış hâle girmek) ya da işi başkasına yaptırmayı verir. Şart dolaylı sağlanır.'),
 (H,'ekim mevsimine girmek','Sürme ve ekme mevsime bağlıdır; IV. bâb "ekim mevsimine girmek" gibi bir zamana girişi anlatabilir, eylemin kendisini vermez. Dolaylı.'),
 (D,'yarık hâline girmek','Yarık, dışarıdan bir fâil olmadan oluşan bir hâldir; toprak kurur ve yarık hâline girer. Hâle giriş şartı doğrudan sağlanır.'),
 (D,'kurtuluş hâline girmek | kurtuluşa erdirmek','Engeli aşan kurtuluş hâline girer; Kur\'ân bu kökü kırk yerde yalnız bu bâbla kullanır. Geçişli okuma da (kurtuluşa erdirmek) mümkündür. Şart sağlanır.'),
 (D,'bâkî hâle girmek | bâkî kılmak','Bâkî olmak bir hâldir; hâle girme ve girdirme kurulabilir. Şart sağlanır.'),
 (D,'seher vaktine girmek','IV. bâb bir zamana girişi de anlatır ("sabaha girmek"); seher vaktine girmek bu kola uyar. Şart sağlanır.'),
 (H,'hileli hâle girmek','Hile bir eylemdir, hâl değildir; bu bâb ancak hilekâr bir tavra girişi anlatabilir. Dolaylı.'),
 (H,'artırma hâline girmek','Fiyat artırma bir hamledir; bâb ancak pazarlığın bir safhasına girişi anlatabilir. Dolaylı.')],
'V': [
 (D,'yavaş yavaş yarılmak, yarıla yarıla açılmak','Sert bir cisim ısı değişimiyle günler içinde yavaş yavaş açılır; olay kademelidir ve zamanla birikir. Şart sağlanır. (Şakk kökü Kur\'ân\'da bu bâbla üç yerde geçer.)'),
 (H,'çiftçiliğe soyunmak','Çiftçiliğe soyunmak (kendini işe vermek) mümkündür; fakat sürme işinin tanımında böyle bir soyunma yoktur. Dolaylı.'),
 (D,'yarıla yarıla açılmak (çatlağın büyümesi)','Çatlak zamanla genişler; oluş kademelidir. Şart sağlanır.'),
 (H,'kurtuluşa çabalamak, kurtulmuş gibi görünmek','Kurtuluş bir erişimdir, kademelenmez; V. bâb ancak ona yönelik çabayı ya da kurtulmuş görünmeyi anlatabilir. Dolaylı.'),
 (H,'kalıcı olmaya çalışmak','Bekâ çabayla değil sebeple sürer; V. bâb çabayı anlatır, hâli değil. Dolaylı.'),
 (D,'sahura hazırlanmak, kendini sahura vermek','Sahur, gecenin sonunda adım adım hazırlanan bir iştir; kademelilik ve işe verilme şartı sağlanır.'),
 (D,'hileye başvurmak, kendini hileye vermek','Hileye başvurmak bir seçimdir ve çabayla yürütülür; kendini işe verme şartı sağlanır.'),
 (H,'fiyatı yavaş yavaş şişirmek','Bahş çoğu kez tek bir danışıklı hamledir; kademelilik bahsin tanımında yoktur, yalnız bazı örneklerde görülür. Dolaylı.')],
'VI': [
 (H,'birbirini yarmak | yarılmış gibi görünmek','Yarmanın karşılıklı yürütülmesi III. bâbın alanıdır; VI. bâb bu manada ağırlıkla "yarılmış gibi görünmek"e gider. Şart zayıf sağlanır.'),
 (H,'sürmede karşılıklı yarışmak','Sürmede karşılıklı yarış mümkündür, ancak yarış III. bâbın alanıdır. Dolaylı.'),
 (H,'yarığı varmış gibi görünmek','Yarık dudaklı gibi görünmek (taklit) kurulabilir; fakat taklidi yapan bir fâili bu sahnede kolay düşünemeyiz. Zayıf.'),
 (D,'kendini kurtulmuş göstermek | birbirine kurtuluş dilemek','Kurtulmuş gibi davranmak ve birbirine kurtuluş dilemek, yapar görünme ve karşılıklılık kollarında kurulur. Şart sağlanır.'),
 (H,'birbirinin bekâsını dilemek','Karşılıklı bekâ dileği mümkündür; kuruluş zayıftır.'),
 (D,'karşılıklı sahur yemek, birbirini sahura çağırmak','Komşular birbirini sahura kaldırır; karşılıklılık sahurun toplumsal pratiğine yerleşiktir. Şart sağlanır.'),
 (D,'birbirini hileyle aldatmak','İki taraf birbirini aldatabilir; simetri vardır. Şart sağlanır.'),
 (D,'birbirinin fiyatını şişirmek','İki danışıklı taraf birbirinin fiyatını yükseltebilir; simetri vardır. Şart sağlanır.')],
'VII': [
 (D,'kendiliğinden yarılmak','Kuruyan toprak fail olmadan yarılır; fâil bastırılmış, hasta özne konumuna geçmiştir (antikausatif). Şart doğrudan sağlanır.'),
 (H,'sürülmeye elverişli hâle gelmek','Yağmurla yumuşayan toprak "sürülüverir" hâle gelebilir; fakat sürmek iradî bir eylemdir, fâil bastırıldığında eylem değil elverişlilik kalır. Dolaylı.'),
 (D,'çatlağın kendiliğinden belirmesi','Çatlak hiçbir failin sonucu değil bir oluştur; antikausatif okuma mananın kendi yapısıdır. Şart sağlanır.'),
 (H,'kendiliğinden kurtuluş hâline girmek','Dışarıdan hiçbir iş olmadan kurtuluşa girmek ancak sınırlı kurulur: kurtuluş genellikle engelin aşılmasıyla gelir. Dolaylı.'),
 (H,'kendiliğinden kalıcı olmak','Bekâ kendiliğinden olabilir ama sebepsiz değildir; fâil bastırıldığında sebep kalır. Dolaylı.'),
 (X,'—','Sahur iradî bir yemedir; fâil bastırılırsa yemek de kalmaz. Kendiliğinden sahur diye bir olay yoktur.'),
 (X,'—','Hile kasıt gerektirir; fâil bastırılırsa hile de kalmaz.'),
 (X,'—','Danışıklı fiyat şişirme planlı bir hamledir; fâil bastırılırsa olay piyasa hareketine dönüşür, bahş olmaktan çıkar.')],
'VIII': [
 (D,'kendi payına yarıp almak','Bir şeyi yarıp bir parçasını kendine ayırmak, yapanın lehine yapılan yarmadır; refleksif-benefaktif şart sağlanır.'),
 (D,'kendi tarlasını sürmek, kendi hesabına ekmek','Kendi tarlasını sürüp kendi hesabına ekmek; şart sağlanır.'),
 (H,'kendini çatlatmak','Kendi eliyle çatlak açmak mümkündür ama nadir ve yapaydır. Zayıf.'),
 (D,'kendi için kurtuluşu elde etmek','Bir kimse kendi adına kurtuluşu elde edebilir; şart sağlanır.'),
 (H,'kendine kalıcılık kazandırmak','Kendine kalıcılık kazandırmak kurulabilir, ancak dolaylıdır.'),
 (D,'kendine seher yemeği hazırlamak','Kendi hesabına sahur sofrası hazırlamak; şart sağlanır.'),
 (D,'kendi çıkarına hile yapmak','Hile kendi çıkar için yapılır; bu bâbın vazifesi hilenin tanımına yakındır. Şart sağlanır.'),
 (D,'kendi lehine fiyatı şişirmek','Danışıklı adam kendi tarafı lehine fiyatı yükseltir; şart sağlanır.')],
'IX': [
 (X,'—','Yarma bir eylemdir; kalıcı ayıp ya da renk hâli değildir.'),
 (X,'—','Sürmek bir eylemdir; ayıp ya da renk hâli değildir.'),
 (D,'yarık dudaklı hâlini almak','Yarık dudak kalıcı bir ayıptır; ayıp hâline girme şartı doğrudan sağlanır.'),
 (X,'—','Kurtuluş ne ayıp ne renktir; hâle girişi başka bâblar anlatır.'),
 (X,'—','Bekâ ne ayıp ne renktir.'),
 (X,'—','Sahur bir yemektir; ayıp ya da renk hâli değildir.'),
 (H,'hileci hâlini almak','Hilekârlık huy olarak bir ayıp sayılabilir ve birinin bu hâle girmesi düşünülebilir; fakat bu eylemden değil huydan gelir. Dolaylı.'),
 (X,'—','Fiyat şişirme bir hamledir; ayıp ya da renk hâli değildir.')],
'X': [
 (D,'yarılmasını istemek','Bir şeyin yarılması istenebilir; talep şartı sağlanır.'),
 (D,'toprağın sürülmesini istemek','Toprağın sürülmesi talep edilebilir; şart sağlanır.'),
 (H,'bir şeyi yarık bulmak, yarık saymak','Yarık hâli istenmez; fakat bir şey yarık bulunabilir ya da yarık sayılabilir (X. bâbın ikinci vazifesi). Dolaylı.'),
 (D,'kurtuluş dilemek','Kurtuluş dilenebilir; Mekâyîs "isteflihî bi-emriki" (kendi işine bak, kurtuluşunu ara) örneğini verir. Talep şartı sağlanır.'),
 (D,'kalıcılık dilemek','Bekâ istenebilir; şart sağlanır.'),
 (D,'sahur istemek','Seher yemeği istenebilir; şart sağlanır.'),
 (H,'hileyi uygun saymak','Hile açıkça talep edilmez, gizli yürütülür; ancak hileyi uygun bulmak mümkündür. Dolaylı.'),
 (H,'artırmayı istemek','Danışıklı artırma açıkça talep edilmez, gizli yürütülür. Dolaylı.')],
'XI': [(H,'iyiden iyiye yarık hâline girmek','Yarık bir ayıp hâli olduğundan şiddeti düşünülebilir (tam yarık dudaklı kesilmek). Şart zayıf sağlanır.')]+[(X,'—','Bu mana ayıp ya da renk hâli değildir; şiddet derecesi kurulamaz.')]*7,
'XII': [(H,'iyiden iyiye yarık hâline girmek (şiddetli)','Yarık bir ayıp hâli olduğundan şiddeti düşünülebilir; ama yeni mana katmaz. Şart zayıf sağlanır.')]+[(X,'—','Bu mana ayıp ya da renk hâli değildir; şiddet derecesi kurulamaz.')]*7,
'XIII': [(H,'iyiden iyiye yarık hâline girmek (azamî şiddet)','Yarık bir ayıp hâli olduğundan en üst şiddeti düşünülebilir; ama yeni mana katmaz. Şart zayıf sağlanır.')]+[(X,'—','Bu mana ayıp ya da renk hâli değildir; şiddet derecesi kurulamaz.')]*7,
}
LAZIM = {'V','VI','VII','IX','XI','XII','XIII'}

# ---- SÜLÂSÎ VE ÖTEKİ VAZİFELER: (hüküm, okuma, gerekçe) × 8 mana --------------
G = {
'fail': [
 (D,'yaran','Eylemin öznesi, toprağı demirle yaran kişidir; özne açık.'),
 (D,'çiftçi, ekinci','Özne, yarılan toprağa tohum atan çiftçidir. Fellâh (mübalağa) aynı kişiyi sürekli meslek sahibi olarak adlandırır; fâil ise işin başındaki hâlini.'),
 (D,'yarık hâlinde bulunan','Hâlin taşıyıcısı (çatlamış toprak, çatlamış dudak) özne konumundadır; iradî fâil yoktur, fakat "bâkî", "sâkin" gibi durumsal fâiller de aynı kalıpla kurulur.'),
 (D,'kurtulan','Özne, engeli aşıp öte yana varan kurtulandır; Kur\'ân\'daki müflih bu özneyi adlandırır.'),
 (D,'bâkî kalan','Özne, geçişten sonra yok olmayan ve kalandır; "bâkî" zaten durumsal bir fâildir.'),
 (D,'sahur yiyen','Özne, şafaktan önce kalkıp yemek yiyen oruçludur.'),
 (D,'hileci','Özne, hileyi kuran ve kandıran kişidir; hasta ayrı bir kişidir.'),
 (D,'fiyatı şişiren danışıklı alıcı','Özne, satıcıyla danışıklı olup fiyatı yükselten kimsedir; gerçek alıcıdan ayrı bir roldür.')],
'meful': [
 (D,'yarılan şey','Hasta, yarılan topraktır (karık); eylem bir nesneye geçer.'),
 (D,'sürülen toprak','Hasta, sürülen tarlanın toprağıdır.'),
 (X,'—','Yarık bir eylem değil hâldir; üzerine eylem geçen bir hasta yoktur. Yarığı taşıyan nesne hasta değil, hâlin taşıyıcısıdır.'),
 (X,'—','Sülâsî kalıpta kurtuluş lâzım bir hâldir: "kurtuluşa eren" vardır, "kurtuluşa erdirilen" yoktur. Hasta ancak kausatif bâblarla (II, IV) doğar.'),
 (X,'—','Bekâ da lâzımdır; "bâkî kılınan" ancak II ya da IV. bâbla çıkar.'),
 (D,'yenen sahur','Hasta, yenen sahur yemeğidir.'),
 (D,'hileye uğrayan','Hasta, aldatılan kişidir.'),
 (D,'fiyatı şişirilen mal','Hasta, fiyatı yükseltilen maldır.')],
'mekan': [
 (D,'yarılan yer','Olay, saban demirinin yarıp geçtiği yerde (tarla, kaya) cereyan eder.'),
 (D,'tarla','Olay, sürülüp ekilen tarlada cereyan eder.'),
 (D,'yarığın bulunduğu yer','Hâl belirli bir uzuvda ya da yüzeyde (dudak, toprak parçası) bulunur; yer, hâlin taşıyıcısıyla örtüşür.'),
 (D,'kurtuluşa erilen yer','Kurtuluşa erilen yer engelin öte yanıdır. Cebel, Lisân\'dan "cennet ehline müflihûn denmesi, ebedî bekâya kavuştukları içindir" diye aktarır; yani kurtuluşa bir yurt düşünülmüştür.'),
 (D,'bekâ yurdu','Bekânın yurdu (dâr-ı bekâ): kalma bir yerde gerçekleşir.'),
 (D,'sahur vakti','Sahur seher vaktine bağlıdır; mekân/zaman kalıbı zamanı da kapsar ve sahur, zamana en sıkı bağlı yemektir.'),
 (H,'hile sahnesi','Hile bir sahnede kurulur, ama yer mananın özünü taşımaz; hileyi ayırt eden kimin kimi aldattığıdır, yer değil.'),
 (D,'pazar yeri','Danışıklı artırma ancak bir pazarda ya da artırma salonunda gerçekleşir.')],
'alet': [
 (D,'yarma aleti (saban demiri)','Yarma vasıtayla yapılır: saban demiri. "Demir demirle yarılır" atasözü (Mekâyîs, Kamus, Zemahşerî) yaran şeyin bir vasıta olduğunu açıkça söyler.'),
 (D,'saban','Sürme bir saban ile yapılır.'),
 (H,'yarığı doğuran sebep','Yarığı doğuran şey (kuruluk, soğuk) bir sebeptir, bir vasıta değil; fâilin elinde tuttuğu bir şey olmadığı için şart ancak yarım sağlanır.'),
 (D,'kurtuluşun anahtarı, vesilesi','Kurtuluşa vesile olan şey, geçişi açan bir anahtar gibidir; yarma aletinin mecâzî uzantısıdır.'),
 (D,'kalıcı kılan vasıta','Bekâyı sağlayan sebep bir vasıta işlevi görür; orucun gücü sahurla bâkî kalır.'),
 (H,'sahur sofrası, kabı','Sahurda kap ve sofra araçtır, ama sahuru sahur yapan araç değil vakit ve niyettir; vasıta ikincildir.'),
 (D,'hile aracı','Hile, sahte belge, tuzak ya da yalan gibi bir vasıtayla kurulur.'),
 (H,'yapay talep (danışıklı kişi)','Yapay talebi taşıyan danışıklı kişi araç gibi kullanılır; ancak kişi olduğu için vasıtadan çok fâile yaklaşır.')],
'merre': [
 (D,'bir defalık yarma','Saban demirinin bir inişi tek bir darbedir; olay sınırlı ve tekildir.'),
 (D,'bir defalık sürüm','Tarlayı bir kez sürmek bir turdur; mevsimde birkaç tur yapılır ve her biri sayılabilir.'),
 (H,'çatlağın bir anda belirişi','Yarık bir hâldir; merre ancak çatlağın belirdiği anı yakalar, hâlin kendisini değil.'),
 (D,'bir defalık kurtuluş','Kurtuluş, engelin aşıldığı tek bir anda gerçekleşir; sınırlı ve tekildir.'),
 (X,'—','Bekâ sürekli bir hâldir; "bir defa bâkî kalmak" kelimenin kendi manasıyla çelişir, çünkü süreklilik tekillikle bağdaşmaz.'),
 (D,'bir öğün sahur','Bir gecenin sahuru bir öğündür; tekil ve sayılabilir.'),
 (D,'bir hile','Tek bir hile hamlesi tekil bir olaydır.'),
 (D,'bir artırma hamlesi','Bir danışıklı bağırış tekil bir hamledir.')],
'heyet': [
 (D,'yarma biçimi | yarılmış pâre, yarık','Yarma birden çok biçimde yapılabilir (derin, sığ, eğri); geriye kalan yarık da bir görünüş olarak "yarılmış pâre" anlamını verir. İki okuma da mümkündür.'),
 (D,'sürme biçimi | karık','Sürme farklı biçimlerde yapılır; geriye kalan karık da bir görünüştür.'),
 (D,'çatlağın görünüşü','Çatlağın görünüşü (ince, yıldız biçimli, uzun) ayırt edilebilir.'),
 (H,'kurtuluşun hâli','Kurtuluşun biçimi ancak hâlin tarzı olarak anlaşılır; ayırt edici mana az.'),
 (H,'kalıcılığın hâli','Süregen bir hâlin ayrı bir biçimi anlamlı bir fark üretmez.'),
 (H,'sahurun yenişi','Sahurun yenişi (aceleyle, bol) ayırt edilebilir, ancak sahuru başka yemeklerden ayıracak bir biçim yoktur.'),
 (D,'hilenin kuruluş tarzı','Hile farklı kuruluş tarzlarıyla ayırt edilir (sahte belge, yalan).'),
 (D,'şişirme biçimi','Fiyat şişirmenin tarzı (kimin hangi sırayla bağırdığı) farklılaşır.')],
'tafdil': [
 (D,'daha çok yaran, daha yarık','Yarma derece kabul eder (daha derin, daha geniş).'),
 (D,'en usta çiftçi','Çiftçilikte beceri derecelendirilir (daha usta).'),
 (D,'daha yarık | yarık dudaklı','İki mana: "daha yarık" (derece) ve "yarık dudaklı" (ayıp). Kalıp kusurlu uzuv adlarını da kurar; yarık dudak eksik bir uzuvdur.'),
 (D,'daha çok kurtulan','Kurtuluş derecelendirilebilir (daha tam, daha geniş).'),
 (D,'daha kalıcı','Kalıcılık süreyle derecelendirilir (daha uzun süren).'),
 (H,'daha çok sahur yiyen','Sahurda derece kurulur (daha bol), ancak bu sahuru anlamlı biçimde derecelendiren bir ölçü değildir.'),
 (D,'daha hilekâr','Hile derecelendirilir (daha kurnaz).'),
 (D,'daha çok şişiren','Şişirme derecelendirilir (daha çok yükselten).')],
'tasgir': [
 (D,'küçük yarık','Yarık küçültülebilir bir ölçeğe sahiptir (ince çatlak).'),
 (D,'küçük tarla, genç çiftçi','Tarla ve çiftçi ölçeklenebilir (küçük tarla, yeni başlayan çiftçi).'),
 (D,'ince çatlak','Çatlak ölçeklenebilir (kıl gibi çatlak).'),
 (H,'küçük kurtuluş; özel ad','Kurtuluşun küçültmesi ya sevgi ya özel ad olarak anlam kazanır (Kamus\'ta Fulayh); ölçekli bir küçüklük olarak zayıf.'),
 (H,'kısa süreli kalıcılık','Bekâ süre vurgusu taşıdığı için "kısa süreli bekâ" kendi içinde gerilim taşır; ancak sevgi ya da özel ad olarak kurulur.'),
 (D,'küçük sahur','Sahur ölçeklenebilir (bir lokma).'),
 (D,'küçük hile','Hile ölçeklenebilir (küçük oyun).'),
 (D,'küçük artırma','Artırma ölçeklenebilir (küçük fark).')],
'mimi': [
 (D,'yarma işi | yarma yeri','Yarma hem bir iştir hem bir yerde yapılır; iki mana da kurulur.'),
 (D,'ekim işi | ekim yeri','Ekim hem iştir hem bir yerde yapılır.'),
 (H,'yarık hâli | yarığın yeri','Yarığın bir işi yok; yer kısmı kurulur, eylem adı kısmı zorlamadır.'),
 (H,'kurtuluşa erme | kurtuluş yeri','Kurtuluş iş değil hâldir; yer kısmı var, eylem adı dolaylı.'),
 (H,'kalma | bekâ yurdu','Bekâ iş değil; yer kısmı (yurt) kurulur, eylem kısmı kurulmaz.'),
 (D,'sahur yeme | sahur vakti','Sahur yeme işidir ve vakti vardır.'),
 (D,'hile yapma | hile yeri','Hile hem iştir hem bir sahnede yapılır.'),
 (D,'artırma işi | pazar','Artırma hem iştir hem pazarda yapılır.')],
'sifat': [
 (D,'yarılmış, yarık','Yarmadan sonra nesnede kalan kalıcı özellik "yarık"tır.'),
 (H,'sürülmüş, ekilmiş','Sürülmüş tarla geçici bir hâldir (mevsim değişince ekilir); kalıcılığı sınırlı.'),
 (D,'yarığı olan, çatlak','Yarığı olan nesne için kalıcı bir niteliktir.'),
 (D,'kurtuluşa ermiş','Kurtulanın kalıcı vasfıdır.'),
 (D,'bâkî','Bâkî olmak zaten bir niteliktir.'),
 (X,'—','Sahur bir eylemdir ve yiyenin üzerinde kalıcı bir özellik bırakmaz.'),
 (H,'hileli, hilekâr','Hile huy hâline gelebilir; fakat bu eylemden değil huydan çıkar.'),
 (H,'şişirilmiş','Şişirilmiş fiyat işlemin sonucunda kalır, ancak mal için kalıcı bir nitelik olmaz.')],
'mubalaga': [
 (D,'çok yaran','Yarmayı çok ve sürekli yapan (işçi, kazıcı) kurulur.'),
 (D,'işi meslek edinmiş çiftçi (fellâh)','Sürüp ekmeyi geçim edinen çiftçi; iş mevsimler boyunca tekrar eder ve meslek hâline gelir.'),
 (H,'çok çatlak','İş yapan fâil yok; "çok çatlak" ancak derece olarak kurulur.'),
 (H,'çok kurtulan','Defalarca kurtulan düşünülebilir ama zorlama.'),
 (X,'—','Bekâda iş ve fâil yok; yoğunluk bildiren kalıp işe bağlıdır.'),
 (H,'çok sahur yiyen','Sahur yılda bir ay yenir; meslek ya da sürekli iş olmaz.'),
 (D,'çok hileci','Hile alışkanlık olarak kurulabilir (çok hileci).'),
 (D,'çok şişiren','Danışıklı artırma bir meslek olarak kurulabilir.')],
'mensub': [
 (D,'yarmaya ait','Yarmayla ilgili alet ve işler "yarmaya ait" olarak adlandırılır.'),
 (D,'çiftçiliğe ait','Çiftçilikle ilgili şeyler; gündelik dilde zaten fellâh üzerinden nisbet kurulur.'),
 (D,'yarığa ait','Yarıkla ilgili şeyler.'),
 (D,'kurtuluşa ait','Kurtuluşla ilgili şeyler (felâhî).'),
 (D,'bekâya ait','Bekâyla ilgili şeyler.'),
 (D,'sahura ait','Sahurla ilgili şeyler.'),
 (D,'hileye ait','Hileyle ilgili şeyler.'),
 (D,'bahşa ait','Bahşla ilgili şeyler.')],
'sinai': [
 (H,'yarıklık','Yarmanın soyut adı "yarma"nın kendisidir; "yarıklık" yarığın hâline gider, yarmaya değil.'),
 (D,'çiftçilik','Çiftçi olma hâli; filâhatın soyut karşılığıdır.'),
 (D,'yarıklık','Hâlin soyut adı; kusurun adı.'),
 (D,'kurtulmuşluk','Kurtulmuş olma hâli.'),
 (D,'bâkîlik','Kalıcı olma hâli.'),
 (H,'sahurluk','Sahurun kendisi yeterli ad; soyut bir niteliğe dönüşmüyor.'),
 (D,'hilekârlık','Hilekârlık huy olarak soyutlanır.'),
 (H,'bahşçılık','Bahşçılık, bahş yapanın niteliği olarak kurulur; mana bahş yapana bağlı.')],
'ismasdar': [
 (D,'yarık, karık (yarma işinin ürünü)','Yarma işinin bıraktığı ürün yarık ya da karıktır; işin kendisi ile ürünü ayrı adlandırılabilir.'),
 (D,'ekin, mahsul','Ekimin ürünü ekin, mahsuldür.'),
 (H,'yarık hâli','Yarık zaten hâlin kendisidir; işten ayrı bir ürün yoktur, ikinci bir mana çıkmaz.'),
 (D,'selâmet, rahat (kurtuluşun ürünü)','Kurtuluşun ardında kalan nimet (selâmet, rahat) ürün olarak adlandırılabilir.'),
 (D,'bakiye, kalıntı','Bekânın ürünü geride kalandır (bakiye).'),
 (D,'sahur yemeği','Eylemin adından yemeğin kendisine geçiş: Mekâyîs\'in "felâh = sahur yemeği" dediği tam budur.'),
 (D,'aldatılmış durum, kazanç','Hilenin ürünü aldatılmış durum ya da kazançtır.'),
 (D,'şişirilmiş fiyat','Bahşın ürünü şişirilmiş fiyattır.')],
'ismcins': [
 (D,'yarık türü, yarıklar takımı','Yarıkların toplu adı (yarık türü).'),
 (D,'çiftçi sınıfı, ekili tarlalar','Çiftçilerin ya da tarlaların topluluğu.'),
 (D,'çatlaklar topluluğu','Çatlakların toplu adı.'),
 (H,'kurtulanlar topluluğu','Kurtuluş sayılan bir şey değildir; ancak kurtulanlar kümesi olarak toplu ad kurulur.'),
 (H,'bâkîler','Bekâ sayılan bir şey değildir; ancak bâkîler kümesi olarak.'),
 (D,'seher yemekleri türü','Sahur yemeklerinin türü.'),
 (D,'hile türü','Hile çeşitleri.'),
 (D,'bahş türü','Bahş çeşitleri.')],
'cem': [
 (D,'yarıklar, yarma işleri','Yarıklar ayrı ayrı sayılır.'),
 (D,'çiftçiler, tarlalar','Çiftçiler ve tarlalar sayılır.'),
 (D,'çatlaklar','Çatlaklar sayılır.'),
 (H,'kurtuluşlar','Kurtuluş hâl adıdır; ayrı ayrı olaylar kabul edilirse çoğul kurulur.'),
 (H,'bekâlar','Bekâ hâl adıdır; ancak ayrı ayrı kalıcılıklar olarak kurulur.'),
 (D,'sahurlar','Her gece ayrı bir sahurdur; ramazanda sayılır.'),
 (D,'hileler','Hileler tek tek sayılır.'),
 (D,'bahşlar','Bahş hamleleri sayılır.')],
'masdar_I': [
 (D,'yarma','Yarma işinin adı.'),
 (D,'toprağı sürüp ekme','Sürüp ekme işinin adı.'),
 (D,'yarık hâlinde bulunma','Yarık hâlinin adı.'),
 (D,'kurtuluşa erme','Erilen hâlin adı (felâh).'),
 (D,'kalıcılık','Kalma hâlinin adı (bekâ).'),
 (D,'seher yemeği yeme','Seher yemeği yeme işinin adı.'),
 (D,'hile yapma','Hile yapma işinin adı (mekr).'),
 (D,'pazarlıkta yapay fiyat artırma','Pazarlıkta yapay artırmanın adı (bahş).')],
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
.dim{opacity:.18}.cd{font-weight:400;font-size:12px;color:var(--mu);margin-top:6px;line-height:1.45}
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
parts.append('<p class="s">Satırda kalıp, sütunda kökün sekiz manası (başlıkta her mananın sahnesi yazılı). Her satırın başında o kalıbın lisans şartı yazılıdır; her hücrede o şartın o manada sağlanıp sağlanmadığı, mananın olay yapısına bakılarak gösterilir. Bir grubun satırına tıklayınca içindeki biçimler (toplam %d) açılır. Aynı vazifenin farklı şekilleri (fa\u2019l, fi\u2019l, fu\u2019l gibi) bu kökte ayrı bir mana ayrımı çıkarmıyor, bu yüzden aynı hükmü alır; tesniye, dişil ve çoğul biçimlerde mana sayılan bir varlık değil de bir hâl ise hüküm yarım dolu daireye düşer.</p>' % len(rows))
parts.append('<div class="tools leg"><span><i class="dot d"></i> şart sağlanıyor</span><span><i class="dot h"></i> şart dolaylı ya da zayıf sağlanıyor</span><span><i class="dot x"></i> şart sağlanmıyor</span><button id="ac">Hepsini aç</button><button id="kp">Hepsini kapat</button><label><input type="checkbox" class="fl" value="d" checked> <i class="dot d"></i></label><label><input type="checkbox" class="fl" value="h" checked> <i class="dot h"></i></label><label><input type="checkbox" class="fl" value="x" checked> <i class="dot x"></i></label></div>')
parts.append('<div class="tw"><table><thead><tr><th>Kalıp</th><th>Arapça</th><th>Okunuş</th>')
for M in MANA:
    parts.append('<th>%s<small>%s</small></th>' % (E(M['ad']), E(M['sahne'])))
parts.append('</tr></thead>')
for g, gcells, members in out:
    kd, bb = kind_of(g)
    cond = (COND_BAB[bb] + ' ' + COND_BABVAZ[kd]) if bb else COND[kd]
    parts.append('<tbody class="gb"><tr class="g"><td class="n" colspan="3">%s <span style="color:var(--mu);font-weight:400">(%d biçim)</span><div class="cd">%s</div></td>' % (E(g), len(members), E(cond)))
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
