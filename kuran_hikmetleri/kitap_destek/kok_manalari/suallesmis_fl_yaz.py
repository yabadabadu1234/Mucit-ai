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

blok('Bir kalıp bir kökte hangi şartla kullanılabilir?',
"""Bir kalıp (vezin) bir kökte üç şartın birlikte tutmasıyla kullanılır; bu üç şart, kullanılanın neden kullanıldığını ve kullanılmayanın neden kullanılmadığını birlikte açıklar.
1. KALIBIN VAZİFESİ KÖKE UYAR MI? Her kalıbın bir vazifesi vardır: fâil işi yapanı, mef'ûl işin yapıldığı şeyi, mekân işin yeri, âlet işin vasıtasını, mübalağa işi sürekli yapanı, ayıp sıfatı vücut kusurunu bildirir. Kök bu vazifeyi taşımıyorsa kalıp kurulmaz. Meselâ yarmak karşılıklı yapılan bir iş olmadığı için karşılıklılık bâbları (III, VI) yarmakta zayıf kalır.
2. KIYÂSÎ MI, SEMÂÎ Mİ? Kıyâsî kalıp kuralla kurulur: kök vazifeye uyuyorsa kalıp caizdir. Semâî kalıp yalnız Arapların o kökte kullandığı biçimdir; tanık yoksa kurulamaz. Fâil, mef'ûl, mekân, âlet, tasğîr, mensûb ve mezîd bâbların masdarları kıyâsîdir. Sülâsî masdarlar, sıfat-ı müşebbehe, mübalağa, ism-i masdar, ism-i cins ve cem'-i mükesser semâîdir.
3. BAŞKA BİR KELİME O VAZİFEYİ ZATEN GÖRÜYOR MU? Kalıp caiz olsa bile Araplar çoğu kez kullanmaz; çünkü aynı vazifeyi görecek bir kelime hazırdır. Kamus ve Vankulu bu rakipleri gösterir: çiftçi için fellâh yanında ekkâr (أَكَّار) ve harrâs (حَرَّاث) vardır; gemici için mellâh vardır.
Bu üç soru bir kalıbı sınıflar: biri kullanılmışsa üçü de tutmuştur; kullanılmamışsa hangisinin tutmadığı yazılabilir.""",
'turetme', 'SABLON.md; istikak.py; Kamus; Vankulu')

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

blok('Kullanılmayan kalıplar neden kullanılmamıştır ve hangisini eklemek caizdir?',
"""Kullanılmayan kalıplar dört sınıfa ayrılır; her sınıfın hükmü kendi sebebine bağlıdır.
A. CAİZ VE ANLAMI UYAR (kıyâsî; yarma sahnesinde karşılığı vardır): bunları eklemek caizdir.
• âlet — miflâh / mif'al (مِفْلَاح): yarmanın vasıtası. Mekâyîs ve Kamus "demir demirle yarılır" atasözünü getirir; yani yaran şey bir vasıtadır. En güçlü adaydır.
• sülâsî fâil — fâlih (فَالِح): yaran. Kullanılmayışının sebebi, fellâhın aynı işi görmesidir (3. şart).
• sülâsî mef'ûl — mefluh (مَفْلُوح): yarılan. Kullanılmayışının sebebi, "yarılan" için eflah ve felhâ gibi rakiplerin bulunmasıdır.
• mekân — mefleh veya mefliḥ (مَفْلَح): yarılan yer, tarla. Kalıp kıyâsîdir; fakat iki biçimden hangisinin kurulacağı fiilin muzâri' harekesine bağlıdır ve kaynaklarımızda yalnız meçhul biçim (yufleh) vardır; muzâri' harekesi bilinmez. Hüküm: caiz, şekli belirsiz.
• merre ve hey'et — felha (فَلْحَة), filha (فِلْحَة): bir defalık yarma ve yarma biçimi. Kıyâsîdir ve anlamı uyar; Kur'ân'da kullanılmayışı, kökün Kur'ân'da iş değil hâl bildirmesindendir.
• mensûb — felhî (فَلْحِيّ): yarmaya mensup. Kıyâsî ve kolaydır.
B. KARDEŞ KÖKLERDE TANIKLI BÂBLAR: yarma sahnesindeki öteki kökler (şakk, ferk, felk) bu bâbları alır. Kur'ân'daki sayıma göre şakk VII. bâbdan 5 kez (inşakkat gibi), felk VII. bâbdan 1 kez (fanfalaqa, 26:63), ferk II. bâbdan 9 ve V. bâbdan 8 kez geçer. Demek ki yarmak kökleri VII, II ve V. bâbları alır; bu bâbların manaları felh için aday olarak aşağıda kurulmuştur.
• VII. bâb — infalaha, infilâh (اِنْفِلَاح): kendiliğinden yarılmak. Caizdir ve en güçlü bâb adayıdır.
• II. bâb — fallaha, tefliyh (تَفْلِيح): iyice, çokça yarmak. Caizdir.
• V. bâb — tefelluh (تَفَلُّح): yarıla yarıla açılmak. Caizdir.
• VIII. bâb — iftilâh (اِفْتِلَاح): kendi için yarmak. Kıyâsîdir, anlamı uyar; kardeş kökte tanık bulunmadı.
• X. bâb — istiflâh (اِسْتِفْلَاح): felâh dilemek. Mekâyîs fiil çekimini verir; masdarı kıyâsî olarak caizdir.
C. ANLAMI TEREDDÜTLÜ: eklenmez, yahut yalnız karşılık gösterilirse eklenir.
• III. bâb — mufâlaha (مُفَالَحَة): karşılıklı yarmak. Yarmak karşılıklı iş değildir; kardeş kök şakk bu bâbda "karşı gelmek, ayrılık" manasına kayar (şikâk), yani manası değişir. Felh için tanık yoktur.
• VI. bâb — tefâluh (تَفَالُح): karşılıklılık bâbı; yarmakta anlamı zayıftır.
• IX. bâb — ayıp ve renk bâbı; eflah bir ayıp sıfatı olduğu için "yarık dudaklı oldu" anlamı mümkündür, fakat bu bâb çok az kökte işler ve tanık yoktur.
• XI, XII, XIII. bâblar: nadir ve mübalağa bâbları; tanık yoktur.
D. CAİZ DEĞİL (semâî; tanık şart): kalıbı kuralla kuramayız.
• sıfat-ı müşebbehe (felîh gibi başka vezinler), ism-i masdar, ism-i cins, cem'-i mükesser (ef'âl, ef'ile …) ve cem'u'l-cem'. Bu kalıplar yalnız Araplar o kökte kullandıysa vardır; kaynaklarımızda bu kökte tanıkları yoktur; eklenemez.
Cem'-i sâlim ise kıyâsîdir: müflihûn ve müflihîn Kur'ân'da vardır; müflihât (kadın cemi) de caizdir.""",
'turetme', 'istikak.py; Kur\'ân korpusu (şakk, ferk, felk); SABLON.md')

blok('Bu kökten eklenmesi caiz olan kelimelerin kısa listesi nedir?',
"""473 biçim, 66 vazifenin tesniye, müennes ve cem' çekimleridir; asıl karar, yukarıdaki sınıflandırmadır. Eklenmesi caiz olanların kısa listesi şudur:
1. miflâh (مِفْلَاح) — yarma aleti, saban demiri
2. fâlih (فَالِح) — yaran
3. mefluh (مَفْلُوح) — yarılan
4. mefleh (مَفْلَح) — yarılan yer, tarla (şekil belirsiz)
5. felha (فَلْحَة) — bir defalık yarma
6. filha (فِلْحَة) — yarma biçimi
7. felhî (فَلْحِيّ) — yarmaya mensup
8. infilâh (اِنْفِلَاح) — kendiliğinden yarılma
9. tefliyh (تَفْلِيح) — iyice yarma
10. tefelluh (تَفَلُّح) — yarıla yarıla açılma
11. iftilâh (اِفْتِلَاح) — kendi için yarma
12. istiflâh (اِسْتِفْلَاح) — felâh dileme
13. müflihât (مُفْلِحَات) — felâh bulan kadınlar
Bu on üç kelimenin hiçbiri Kur'ân'da ve kaynaklarımızda tanıklı değildir. Kıyâsî kuralla caiz görülen adaylardır; Arapların bu kökten fiilen kullandığı anlamına gelmez.""",
'turetme', 'istikak.py')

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
