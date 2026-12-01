"""فلح kökünü mana suâlleriyle yazar (F 3-I 416). Ham kök dosyası değişmez; çıktı suallesmis/فلح.json."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent
K = 'فلح'
B = []


def blok(sual, cevap, tur='', kaynak=''):
    B.append({'sual': sual, 'cevap': cevap.strip(), 'tur': tur, 'kaynak': kaynak})


blok('Bu kök hangi sahneden doğmuştur?',
"""Bu kök, çiftçinin saban demiriyle toprağı yarışı sahnesinden doğmuştur. Arapça kök sözlüğü Mekâyîs, kökün iki aslı olduğunu söyler: biri yarmak, öbürü kurtuluş ve bekâ. Başka bir kök sözlüğü olan Cebel ise bu iki aslı tek manzarada toplar: kuruluk veya sertlik yüzünden bütün bir cisimde (toprakta, dudakta, başta) açılan yarık, içinden geçilebilen bir yol demektir. Manzara şudur: toprak yarılır, yol açılır, engeli aşan karşı yakaya geçer ve kurtulur. Kurtuluşa "felâh", çiftçiye "fellâh" denmesi aynı manzaradandır.""",
'imge', 'Mekâyîs; Cebel')

blok('Bu köke "kurtuluş" manasını neden vermişler?',
"""Araplar zaferi ve murâda ermeyi, bir şeyin açılması ve içinden geçilmesi olarak düşünür. Cebel bunu başka sözlerle de gösterir: "fâze" ve "felece alâ hasmihî" hasmına galip gelip zafer kazandı demektir; "fetih" zafer ve yardımdır; "fetâha" yardım etmektir; "isteftehallâhe alâ fülânin" Allah'tan filâna karşı zafer istedi demektir. Hepsinde zafer, kapalı bir şeyin açılması olarak anlatılır. Yarmak kökünden gelen "eflaha" da böyle anlaşılır: çetin bir işi aşıp zafer ve kurtuluşa erdi, önünde yol açıldı. Yani bu köke kurtuluş manası keyfî verilmemiştir; aynı düşünce Arapçanın başka kelimelerinde de görülür.""",
'turetme', 'Cebel')

blok('Bu kök hangi manalara gelir?',
"""Kök iki dala ayrılır; her mananın yanında hangi kelimede ve hangi kaynakta görüldüğü yazılıdır.
YARMAK DALI
• yarmak, toprağı yarmak: felh (Kamus, Vankulu)
• toprağı sürmek: "felahtu'l-arz", yani toprağı yardım, sürdüm (Mekâyîs)
• çiftçi: fellâh (Mekâyîs, Vankulu, Kamus, Luggat); Kamus'a göre gemici ve mükârî de "fellâh"tır, çünkü biri denizi, öbürü yolu yarar
• çiftçilik: filâhat (Kamus, Kubbealtı, Luggat)
• alt dudaktaki yarık ve yarık dudaklı kimse: felha ve eflah (Mekâyîs, Zemahşerî); Antere el-Absî bu yüzden "el-Felhâ" diye anılırdı
• "demir demirle yarılır": atasözü (Mekâyîs, Kamus, Zemahşerî)
KURTULUŞ DALI
• kurtuluş, murâda erme: felâh (Kubbealtı, Luggat, Vankulu)
• felâh bulmak: iflâh; Kamus şöyle sayar: matlûba ermek, korktuğu şeyden veya cezadan, gam ve sıkıntıdan kurtulmak, nimet ve rahatta kalıcı olmak (Kamus, Kubbealtı)
• kurtulan: müflih (Kubbealtı)
• bekâ, hayırda kalıcı olmak (Mekâyîs, Zemahşerî, Vankulu)
• sahûr yemeği: felâh (Mekâyîs, Vankulu, Zemahşerî); çünkü orucun gücü onunla bâkî kalır
• "isteflihî bi-emriki": kendi işine bak, kurtuluşunu ara (Mekâyîs)
• özel adlar: Muflih, Felâh, Fulayh, Eflah (Kamus)
BAĞI YAZILMAYAN İKİ MANA
• hile ve bahş (pazarlıkta yapay fiyat artırmak): Kamus kaydeder, yarmakla bağını söylemez.""",
'turetme', 'Mekâyîs; Zemahşerî; Kamus; Vankulu; Kubbealtı; Luggat')

blok('Her mana yarmaktan hangi yolla çıkmıştır?',
"""Manalar üç yolla birbirinden çıkar. Adlar türeme şablonumuzdandır (SABLON.md, M ekseni): daraltma (tahsîs: genelden özele), genişletme (tevessü': özelden genele) ve benzerlik yahut bitişiklik bağı (mecâz).
1. Yarmak → toprağı sürmek: daraltma. Yarmak her şeyi yarmaktır; sürmek yarılan şeyin toprak olduğu özel hâldir.
2. Sürmek → fellâh: işi yapanın adı. Kalıp (fa''âl) işi sürekli yapanı bildirir; böylece iş, meslek adına dönüşür. Vankulu bunu açıkça söyler: ekinci "ekin için yeri yardığına binâen" fellâh dendi.
3. Fellâh → gemici, mükârî: genişletme. Yarılan şey toprak olmaktan çıkar, deniz ve yol olur (Kamus).
4. Sürmek → filâhat: işin kendisinin adı, sanat adı.
5. Toprak yarığı → dudak yarığı: şekil benzerliği; aynı yarık bir uzuvda görülür. Cebel "toprağın gövdesindeki, dudaktaki ve baştaki yarık" diyerek bunu tek sahnede toplar.
6. Dudak yarığı → eflah, el-Felhâ: yarığı olanın sıfatı, sonra lâkabı.
7. Yarık → kurtuluş: benzerlik bağı; yarık geçittir, geçit engelin aşılmasıdır (Cebel).
8. Kurtuluş → bekâ: bitişiklik bağı; kurtulan kalır (Mekâyîs, Zemahşerî, Vankulu, Kamus).
9. Bekâ → sahûr: sebep ve netice bitişikliği; orucun bekâsı sahûrladır (Mekâyîs, Zemahşerî, Vankulu).
10. Yarmak → hile, bahş: Kamus bu iki mananın bağını yazmaz; bağ kurulmamıştır.""",
'turetme', 'SABLON.md; Mekâyîs; Cebel; Zemahşerî; Vankulu; Kamus')

blok('Bu yolların doğru olduğu nasıl bilinir?',
"""Üç sınama vardır; her sınamanın sonucu yukarıdaki on bağ için ayrı ayrı çıkar.
BİRİNCİ SINAMA: kaç ayrı eser aynı bağı söylüyor?
• Yarmak → sürmek, sürmek → fellâh, dudak yarığı ve sahûr bağları üç veya daha çok eserde birbirini tutar; bunlar sağlamdır.
• Kurtuluş → bekâ bağını Mekâyîs, Zemahşerî, Vankulu ve Kamus söyler; sözlüklerde sağlamdır; ancak Kur'ân'da işlemez (üçüncü sınama).
• Yarık → kurtuluş bağını yalnız Cebel açıkça kurar. Mekâyîs ikisini "iki ayrı asıl" sayar ve aralarına bağ koymaz. Bu bağ tek kaynaklıdır.
• Hile ve bahş mananın bağını hiçbir kaynak kurmaz; bunlar bağsız kalır.
İKİNCİ SINAMA: aynı yol başka kelimelerde de işliyor mu? Cebel'in "fâze, felece, fetih, fetâha, isteftaha" sıralaması zaferi açılmayla anlatan bir söz ailesi gösterir; yarık → kurtuluş yolu bu kökün özel bir icadı değildir. Kamus'un fellâh için gemici, ekinci ve mükârîyi aynı yere koyması da "yaran herkes" yolunun yalnız toprağa bağlı olmadığını gösterir.
ÜÇÜNCÜ SINAMA: Kur'ân'ın kullanımıyla çelişiyor mu? Cebel, felâhın bekâ diye anlaşılmasını Kur'ân için uygun bulmaz; çünkü "Yeryüzünde bulunan herkes fânîdir" (55:26) buyrulmuştur. Demek ki kurtuluş → bekâ bağı sözlüklerde sağlam olsa da Kur'ân'daki kullanımda işlemez.""",
'turetme', 'Mekâyîs; Cebel; Kamus; Zemahşerî; Vankulu')

blok('Kur\'ân bu kökü hangi manada kullanır?',
"""Kur'ân bu kökü kırk yerde yalnız kurtuluş ve zafer manasında kullanır. Dikkat çeken üç nokta vardır:
• Kırk geçişin kırkı da if'âl (IV) bâbındandır: yirmi yedisi fiil ("eflaha", "tuflihûn", "yuflihu" gibi), on üçü ism-i fâildir (müflihûn, müflihîn).
• Yarmak dalından hiçbir kelime Kur'ân'da geçmez: ne felh, ne fellâh, ne filâhat. Bekâ ve sahûr manaları da yoktur.
• Kur'ân'da "felâh" diye bir masdar da geçmez; yalnız fiil ve ism-i fâil vardır. Fiil de hiçbir yerde mef'ûl almaz: "felâh buldu", "felâh bulur" demektir, yani lâzımdır. Sülâsî "falaha" yarmak (geçişli) iken IV. bâbın "eflaha"sı "yarığı aşıp kurtuluşa girdi" gibi bir hâle girmeyi bildirir.""",
'kuran', 'kuran; morfoloji; Cebel')

blok('"Fellâh" kelimesi Arapçanın kendi malı mıdır?',
"""İki görüş vardır ve ikisinde de yarmak ile sürmek arasındaki bağ değişmez.
• Arap kök sözlükleri (Mekâyîs, Vankulu) fellâhı yarmaktan türetir: yeri yarar, onun için fellâhtır.
• Vikisözlük, "çiftçi" manasının Aramîcedeki פלחא / ܦܠܚܐ (pallāḥā, işçi, köylü) kelimesinden ödünç alındığını sanır; gerekçe, Arapça konuşanların göçebe, Aramîce konuşanların çiftçi olmasıdır. Bu doğruysa "sürmek" fiili isimden türemiştir. Vikisözlük yalnız çiftçi manasını ödünç sayar.
• EtymArab kökü Ana Sâmîce *PLX̣ ("yarmak, toprağı sürmek, işlemek") köküne bağlar; yani kök bütün Sâmî dillerin ortak malı olabilir. Vennemann İngilizce fallow ve plough ile Almanca Pflug'un da bu aileden iktibas edilmiş olabileceğini söyler, fakat ses bilgisi ayrıntılarının çetin olduğunu da ekler.""",
'etimoloji', 'Mekâyîs; Vankulu; Vikisözlük; EtymArab')

blok('Bir kalıbın bir kökte mümkün olduğu nasıl ispatlanır?',
""""Kıyâsî değilse caiz değildir" hükmü bir ispat değildir; lügavî yerleşmemiş olmak mantıkî imkânsızlık demek değildir. Bir kalıbın bir kökte mümkün olduğu üç adımda ispatlanır ve üç ayrı soru birbirine karıştırılmaz.
ADIM 1 — KALIBIN VAZİFESİ BİR İLİŞKİDİR. Her kalıp işle ilgili bir ilişkiyi bildirir: fâil işi yapanı; mef'ûl işin yapıldığı şeyi; âlet vasıtayı; mekân yeri; merre bir defayı; hey'et biçimi; III. bâb (mufâ'ale) iki tarafın birbirine karşı yaptığı işi; VI. bâb (tefâ'ul) bu karşılıklılığı veya birbirinden ayrılmayı; V. bâb (tafa''ul) işin yavaş yavaş olmasını; VII. bâb (infi'âl) işin kendiliğinden olmasını; VIII. bâb (ifti'âl) işin kendi lehine yapılmasını; IX. bâb (if'ilâl) ayıp ve renk hâline girmeyi; X. bâb (istif'âl) işin istenmesini; IV. bâb (if'âl) bir hâle girişi ve girdirmeyi.
ADIM 2 — KÖKÜN SAHNESİNDE O İLİŞKİNİN KARŞILIĞI VAR MI? Yarma sahnesinin parçaları şunlardır: iş (yarmak), yapan (çiftçi), yapılan (toprak), vasıta (demir, saban), yer (tarla), sonuç (yarık, geçit), iki taraftan yapılması (iki uçtan delip ortada buluşmak), kendiliğinden oluşu (kuruyan toprağın çatlaması), yavaş yavaş oluşu, kendi payına yarıp alma. Bu parçalardan her biri bir kalıbın vazifesine denk gelir. Karşılığı varsa kalıp mantıken mümkündür. Karşılığı olmayan kalıp mantıken çelişkili olur; yarmak kökünde hiçbir kalıp çelişkili çıkmamıştır.
ADIM 3 — YENİ MANA KATIYOR MU? Kalıbın verdiği mana mevcut bir kelimeninkiyle aynıysa (aynı masdarın başka bir şekli gibi) ikinci bir biçim yeni bilgi vermez; bu bir yasak değil gereksizliktir.
ÜÇ AYRI ETİKET: MANA (mümkün, çelişkili), ŞEKİL (kural belirliyor, aileden seçiliyor, belirsiz), YERLEŞME (Arap kullanımında tanıklı, aile köklerde tanıklı, tanıksız). "Araplar şöyle söyler" ancak tanıklı biçime yazılır; mümkün fakat tanıksız olana "türetilebilir" denir.
"Semâî" etiketi bir yasak değil, şekil seçiminin kuralla belirlenemediğini söyler: vazife mümkündür, hangi şekilde kurulacağı belirsizdir. Bu belirsizlik aileden gelen tanıklarla kısmen giderilir (aşağıdaki blok).""",
'turetme', 'SABLON.md; mustak_kanit')

blok('Yarma ailesinde hangi kalıplar yaşar?',
"""Elimizdeki sözlük kayıtlarında mânâsında yarmak, kesmek, delmek, yarık, delik veya çatlamak geçen 27 kök vardır: صدع ذبح كدي حسم قلم ثقب جذذ فتق مخر قطع بتل عقر شقق قدد بتك جبب خضد قصف نقب صرم قنط خرق بتر فري نحر قرض شكك. Bu köklerin kaç tanesinde hangi vazife tanıklıdır, aşağıdadır. Aynı kelime birden çok gruba yazıldığı için yalnız vazifesi kayıtta açık olan gruplar sayıldı.
• II. bâb masdarı: 10 kök (meselâ tezbîh: boğazlama; teskîb: ziyâde delmek)
• VII. bâb masdarı: 8 kök (inhisâm: kesilmek; insikâb: delik delinmek; inşikâk: yarılma, bölünme)
• sülâsî mef'ûl: 7 kök (meskûb: delinmiş; maktû': kesilmiş; meczûz: kesilmiş)
• âlet: 5 kök (miskab: matkap, delme aleti; mikdâd)
• III. bâb masdarı: 5 kök (mukâta'a; şikâk: uyuşmazlık, ayrılık)
• VIII. bâb masdarı: 5 kök (iktitâ': bir nesneden bir pâre bölüp almak)
• sülâsî fâil: 4 kök (sâkıb: delen; hâriķa: yırtan)
• hey'et (fi'le): 4 kök (kıt'a: bir bölük, bir pâre)
• mekân: 1 kök (maktaʿ: kesim yeri)
• IV. bâb masdarı: 1 kök (ikrâd: borç verme); X. bâb masdarı: 1 kök (istikrâd: borçlanma)
• merre (sülâsî), V., VI., IX., XI., XII., XIII. bâblar: bu 27 kökte tanık yok. Ancak şakk kökü Kur'ân'da V. bâbdan üç yerde geçer ("yeşşakkak": yarıla yarıla açılır).
Mekâyîs ve Cebel'in verdiği yarma ailesi bu sayede aynı kalıplarda buluşur: yarmak köklerinde alet, mef'ûl, fâil, kendiliğinden oluş ve karşılıklı iş yaşar.""",
'turetme', 'mustak_kanit; kuran')

blok('Bu kökte kullanılan kalıplar neden bilhassa kullanılmıştır?',
"""Kullanılan yedi kalıbın her birinin vazifesi, yarma sahnesinin bir parçasına denk gelir.
• fellâh (فَلَّاح, fa''âl): Bu kalıp sürekli iş ve meslek sahibini bildirir. Çiftçilik tek seferlik bir iş değil, meslektir; Kamus ve Vankulu'nun aynı kalıptan saydığı ekkâr, harrâs ve mellâh da meslek adıdır. Bu yüzden fâil kalıbı (fâlih) yerine bu kalıp tutmuştur.
• filâhat (فِلَاحَة, fi'âle): Bu kalıp iş ve sanat adı bildirir. Kamus "ekincilik sanatına denir" der; Kubbealtı "toprağı sürüp ekme işi" der.
• felh (فَلْح, fa'l): Eylemin kendisini bildiren çıplak masdardır; Kamus ve Vankulu "yarmak" diye kaydeder.
• felâh (فَلَاح, fa'âl): Kurtuluş bir iş değil, varılan bir hâldir; Mekâyîs bunu "bekâ ve fevz" diye hâl olarak tarif eder. (Kaynaklar kalıp seçimini ayrıca gerekçelendirmez; bu okuma kalıbın hâl bildirme vazifesine dayanır.)
• eflah ve felhâ (أَفْلَح، فَلْحَاء, af'al-fa'lâ'): Bu kalıp ayıp ve kusur sıfatı kalıbıdır (a'mâ, kör, gibi). Yarık dudak bir vücut kusuru olduğu için bu kalıba girmiştir. Bu kalıp tafdîl (daha yarık) kalıbıyla aynı yazılır, fakat burada "yarık dudaklı" demektir, kıyaslama yoktur.
• muflih ve iflâh (مُفْلِح، إِفْلَاح, IV. bâb): IV. bâb bir hâle girmeyi veya girdirmeyi bildirir. Kubbealtı iflâhı "kötü bir durumdan kurtulup iyi duruma girme" diye tarif eder; sözlük "girme" kelimesini kullanır. Yarığı aşıp kurtuluş hâline girmek, bu bâbın vazifesidir. Kur'ân'ın bu kökü yalnız bu bâbdan kullanması bundandır.
• fulayh (فُلَيْح, tasğîr): Küçültme ve sevgi kalıbıdır; Kamus onu Muflih, Felâh ve Eflah ile birlikte erkek adları arasında sayar.
• Ek olarak X. bâb: Mekâyîs "isteflihî bi-emriki" diyerek talep bâbını gösterir: "kurtuluşunu ara."
Özet: bir kalıp bu kökte ancak vazifesi yarma sahnesinin bir parçasına denk gelirse ve kaynakta işitilmişse görünür.""",
'turetme', 'Kamus; Vankulu; Kubbealtı; Mekâyîs; Kur\'ân')

blok('Kullanılmayan her kalıp bu köke uygulanınca ne mana verir ve hükmü nedir?',
"""Her kalıp felh (yarmak) köküne vazifesiyle uygulanır; sonra aile tanığına bakılır. Üç hüküm vardır: TANIKLI (aile köklerinde dört ve daha çok tanık veya Kur'ân'da kardeş kök tanığı), AZ TANIKLI (bir ila üç tanık), TANIKSIZ AMA MÜMKÜN (aile köklerde tanık yok, fakat sahnede karşılığı var). Hiçbir kalıp çelişkili çıkmamıştır.
TANIKLI
• âlet — miflâh / miflah (مِفْلَاح): yarmanın vasıtası, saban demiri. Mekâyîs, Kamus ve Zemahşerî "demir demirle yarılır" atasözünü getirir; yani yaran şey bir vasıtadır. Ailede miskab (matkap) ve mikdâd aynı vazifede.
• sülâsî fâil — fâlih (فَالِح): yaran. Fellâh işi sürekli yapanı, fâlih işi yaptığı andaki yapanı bildirir; fark vardır. Ailede sâkıb ve hâriķa.
• sülâsî mef'ûl — mefluh (مَفْلُوح): yarılan şey. Ailede meskûb (delinmiş).
• II. bâb — teflîh (تَفْلِيح): iyice ve çokça yarmak. Ailede teskîb "ziyâde delmek"; felk kökünde teflîk aynı kalıpla "bir nesneyi yarmak".
• III. bâb — mufâlaha (مُفَالَحَة): iki tarafın birbirine karşı yarması: iki uçtan delip ortada buluşmak, tünel açmak. Yarma karşılıklı yapılabilen bir iştir. Ailede mukâta'a ve şikâk (mufâ'ale ve fi'âl) bulunur; bu bâb yarma kökünde çoğunlukla ilişkiyi yarıp koparma (ayrılık, uyuşmazlık) veya karşılıklı kesişip bölüşme (mukâta'a) manasında yaşamıştır. Felh için bu iki mana da mümkündür.
• VII. bâb — infilâh (اِنْفِلَاح): kendiliğinden yarılma. Ailede inşikâk, insikâb, inhisâm; kardeş kök felk'te infalaqa (26:63). En güçlü adaydır.
• VIII. bâb — iftilâh (اِفْتِلَاح): kendi payına yarıp almak. Ailede iktitâ' "bir nesneden bir pâre bölüp almak" tam aynı vazifedir.
AZ TANIKLI
• mekân — mefleh veya mefliḥ (مَفْلَح): yarılan yer, tarla. Ailede maktaʿ (kesim yeri). Şekil fiilin muzâri' harekesine bağlıdır; kaynaklarımızda yalnız meçhul biçim (yufleh) vardır, hareke bilinmez.
• hey'et — filha (فِلْحَة): ailede dört kök bu kalıbı taşır, fakat dördü de biçim değil yarılmış pâre bildirir (kıt'a); bu yüzden "yarma biçimi" manası az tanıklıdır, "yarılmış pâre, yarık" manası ise tanıklıdır.
• V. bâb — tefelluh (تَفَلُّح): yavaş yavaş yarılmak, çatlayıp açılmak. Kur'ân'da şakk kökü bu bâbdan üç yerde geçer; aile köklerinde başka tanık yok.
• X. bâb — istiflâh (اِسْتِفْلَاح): felâh dilemek, yarma (kurtuluş) talebi. Mekâyîs "isteflihî bi-emriki" fiil çekimini verir; ailede istikrâd (borçlanma).
• IV. bâbın geçişli vazifesi — iflâh (kurtuluşa erdirmek, yarmak yoluyla bir hâle girdirmek): ailede ikrâd (borç verme, başkasına bir pâre verme).
TANIKSIZ AMA MÜMKÜN
• merre — felha (فَلْحَة): bir defalık yarma. Kural her fiile uygulanır; ailede tanık yok; ihtiyaç zayıf.
• mensûb — felhî (فَلْحِيّ): yarmaya mensup. Nisbet her ismin üzerine gelir.
• VI. bâb — tefâluh (تَفَالُح): birbirinden ayrılarak yarılmak veya birbirini yarmak; III. bâbla aynı gerekçe, kardeş kökte tanık yok.
• IX. bâb — iflahha (اِفْلَحَّ): yarık dudaklı hâline girmek. Vazife ayıp ve renk hâline girmektir; eflah ayıp sıfatı olduğu için sahnede karşılığı vardır; tek bir mana verir.
• XI, XII, XIII. bâblar: IX. bâbın şiddet hâlleridir ("iyiden iyiye yarık dudaklı oldu"); yeni mana vermez.
• sıfat-ı müşebbehe — felîh (فَلِيح): yarılmış (kalıcı vasıf). Ailede şakîk "yarılmış nesnenin öbür parçası" aynı kalıbı taşır.
• mübalağa — felûh veya miflâh (فَلُوح، مِفْلَاح): çok yaran. Ailede fa'ûl ve mif'âl.
• ism-i masdar, ism-i cins, cem'-i mükesser: vazife mümkündür; şekil belirsizdir (sonraki blok).""",
'turetme', 'mustak_kanit; kuran; Mekâyîs; Zemahşerî; Kamus')

blok('Vazifesi mümkün fakat şekli belirsiz kalıpların şekli nasıl seçilir?',
"""Şekil seçimi yarma ailesindeki dağılıma bakılarak yapılır; ailenin kendi eğilimi, tek bir kökün sessizliğinden daha çok bilgi verir. Yarma ailesinde (27 kök) şekil sayıları şöyledir:
• sıfat-ı müşebbehe: fa'l 18, fa'al 7, fa'îl 5, fu'âl 4, fu'ul 4, fa'il 4, fa'ul 4, fa'âl 3, fa'ûl 2
• mübalağa: fa'îl 5, mif'âl 3, fa'ûl 2 (fellâh fa''âl ayrı bir şekil olarak tanıklıdır)
• cem'-i mükesser: fu'ûl 8, fa'al 7, fi'âl 5, fu'al 5, mefâ'il 3, fi'al 3, fu'ul 3
• sülâsî masdar: fa'l 18, fu'ûl 8, fa'al 7, fu'l 7, fi'âl 5, fa'îl 5
Bu sayılar şu hükmü verir: yarma ailesinde en çok görülen şekil çıplak fa'l'dir (yarmak: felh); sıfat için ikinci tercih fa'îl'dir (felîh), mübalağa için fa'îl ve mif'âl'dir, cem' için fu'ûl'dür (fulûh). Bunlar aile eğilimidir, hüküm değildir; felh kökünde Arapların hangisini söylediği tanıkla belirlenir.
Bir sarf kaidesi şekli belirler: ayıp sıfatı (af'al-fa'lâ') cem'i fu'l şeklini alır (a'ma: umy). Eflah için cem' bu kuralla fulh (فُلْح) çıkar.
Önemli bir sınır: bu sayımlarda aynı kelime birden çok gruba yazılmıştır; bu yüzden semâî gruplarda (sıfat, ism-i cins, ism-i masdar, cem') ailedeki kök sayısı vazife değil şekil düzeyinde okunmalıdır.""",
'turetme', 'mustak_kanit')

blok('Bu kökten türetilebilen kelimelerin kısa listesi nedir?',
"""Aşağıdaki listede her kelimenin hükmü etiketlidir; hiçbiri Kur'ân'da veya kaynaklarımızda tanıklı değildir, hepsi "türetilebilir"dir.
TANIKLI AİLE
1. infilâh (اِنْفِلَاح) — kendiliğinden yarılma
2. miflâh (مِفْلَاح) — yarma aleti, saban demiri
3. teflîh (تَفْلِيح) — iyice yarma
4. mefluh (مَفْلُوح) — yarılan
5. fâlih (فَالِح) — yaran
6. iftilâh (اِفْتِلَاح) — kendi payına yarıp alma
7. mufâlaha (مُفَالَحَة) — iki taraftan yarıp buluşma, karşılıklı yarma
AZ TANIKLI
8. mefleh (مَفْلَح) — yarılan yer, tarla (şekil belirsiz)
9. filha (فِلْحَة) — yarılmış pâre; yarma hâli
10. tefelluh (تَفَلُّح) — yavaş yavaş yarılmak
11. istiflâh (اِسْتِفْلَاح) — felâh dilemek
TANIKSIZ AMA MÜMKÜN
12. felha (فَلْحَة) — bir defalık yarma
13. felhî (فَلْحِيّ) — yarmaya mensup
14. tefâluh (تَفَالُح) — karşılıklı yarılma
15. felîh (فَلِيح) — yarılmış
16. fulh (فُلْح) — yarık dudaklılar (eflah'ın cemi, kuralla)
Motorun 473 biçimlik çıktısı bu vazifelerin tesniye, müennes ve şekil varyantlarını sayar; asıl karar bu listedir.""",
'turetme', 'istikak.py; mustak_kanit')

blok('Bu kökün bu manaya geldiğini aklımda nasıl tutarım?',
"""Üç basamaklı bir zincir ve bir cümle yeter.
ZİNCİR: saban → yarık → yol → engel aşılır → kurtuluş. Her basamak yukarıdaki yollardan birine karşılık gelir: saban (sürmek), yarık (yarmak), yol (benzerlik bağı), engelin aşılması (zafer ve kurtuluş).
CÜMLE: "Felâh, yarıp geçenin kurtuluşudur."
ÜÇ ÇIPA
• "Fellâh" kelimesini çiftçi diye zaten bilirsiniz; Kamus'un gemici ve mükârîyi de fellâh saymasını hatırlayın: yaran herkes.
• Kur'ân'da yalnız kurtuluş dalı geçer: kırk yerde "eflaha, tuflihûn, yuflihu, müflihûn". Yarmak dalı hiç geçmez.
• "İflâh" Türkçede çoğunlukla olumsuz geçer ve aynı manzarayı korur: "iflâh olmamak", kötü durumdan kurtulamamak, yani yarığı aşamamaktır (Kubbealtı).""",
'hafiza', 'Cebel; Kamus; Kubbealtı')

json.dump({'kok': K, 'baslik_suali': 'Felâh ile fellâh aynı kökten midir? (ف-ل-ح)', 'bloklar': B},
          open(HERE / 'suallesmis' / (K + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B))
