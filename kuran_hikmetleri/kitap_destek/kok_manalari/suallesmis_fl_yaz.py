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

blok('Bu kökten başka hangi manalar türetilebilir ve hangi yollar kullanılmamıştır?',
"""Kalıp yolu, elimizdeki motorun hesabına göre 66 gruba ve 473 biçime ayrılır. Bunlardan yalnız yedi grupta kaynaklarda tanıklı kelime vardır:
KULLANILMIŞ
• sülâsî masdar: felh (yarmak), felâh, filâhat
• IV. bâb masdar: iflâh
• IV. bâb ism-i fâil: müflih
• mübalağa: fellâh (çiftçi)
• tafdîl: eflah (en yarık, yarık dudaklı); müennesi felhâ (el-Felhâ)
• tasğîr, özel ad: fulayh (Kamus, adlar arasında)
• X. bâb: "isteflihî" (emir; Mekâyîs). Bu bir fiil çekimidir; masdarı ve müştakları kaynaklarda yok.
KULLANILMAMIŞ (motor kalıbı üretiyor, kaynakta tanığı yok)
• sülâsî ism-i fâil ve ism-i mef'ûl; mekân ve zaman; âlet; merre; hey'et; sıfat-ı müşebbehe; mensûb; masdar-ı sınâî; ism-i cins; cem' kalıpları
• II, III, V, VI, VII, VIII, IX, XI, XII, XIII. bâblar (IV kullanılmıştır; X yalnız emir çekimiyle tanıklıdır)""",
'turetme', 'istikak.py; mustak_kanit')

blok('Bütün yollar kullanılsa elimize ne geçer?',
"""Aşağıdaki liste, kalıbın kendi anlamıyla "yarmak, sürmek" mananın birleşiminden kurulmuştur. Kaynakta tanığı olmayanlar aday sayılır; Kur'ân'da bunlardan hiçbiri geçmez.
sülâsî
• fâlih (فَالِح): yaran, süren
• mefluh (مَفْلُوح): yarılan, sürülen; yarık dudaklı
• mefleh (مَفْلَح): yarma yeri, sürülen tarla
• miflâh (مِفْلَاح): yarma aleti, saban demiri
• felha (فَلْحَة): bir defalık yarma
• filha (فِلْحَة): yarma biçimi
• felîh (فَلِيح): yarık hâlde duran
• felhî (فَلْحِيّ): yarmaya ve çiftçiliğe mensup
• ef'âl cemi: efláh (أَفْلَاح): yarıklar
BÂBLAR
• II taf'îl (تَفْلِيح): iyice yarma, çokça yarma
• III mufâ'ale (مُفَالَحَة): karşılıklı yarma, yarışma
• V tafa''ul (تَفَلُّح): yarıla yarıla açılma
• VII infi'âl (اِنْفِلَاح): kendiliğinden yarılma
• VIII ifti'âl (اِفْتِلَاح): kendi için yarma
• X istif'âl (اِسْتِفْلَاح): felâh dilemek, felâh aramak (fiil çekimi "isteflihî" Mekâyîs'te vardır)
Motorun 473 biçimlik tam çıktısı bu listenin ham hâlidir; burada manaca birbirinden ayrışan on beş örnek yazıldı.""",
'turetme', 'istikak.py; kalıp anlamları')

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
