"""فلح kökünün verisini suâl–cevap düzenine koyar (F 3-I 416). Ham kök dosyası değişmez; çıktı suallesmis/فلح.json."""
import json, sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'turetme_motoru'))
from ehemmiyet_isaretle import ehemmiyetli

K = 'فلح'
d = json.load(open(HERE.parent.parent / 'kelime_kaydi' / 'kuranda_var' / 'kokler' / (K + '.json'), encoding='utf-8'))


def tem(x):
    return re.sub(r'\s+', ' ', ehemmiyetli(x or '').replace('amp;','')).strip()


def lug(eser, madde_adi=None):
    out = []
    for m in d['lugat'].get(eser, []):
        if madde_adi and m.get('madde', '').lower() != madde_adi.lower():
            continue
        if 'manalar' in m:
            t = ' '.join(tem(mn.get('tanim')) for mn in m['manalar'] if tem(mn.get('tanim')))
        else:
            t = tem(m.get('metin'))
        if t:
            out.append(t)
    return out


def blok(sual, cevap, tur='', kaynak=''):
    return {'sual': sual, 'cevap': cevap, 'tur': tur, 'kaynak': kaynak}


B = []
B.append(blok('Bu kök hangi sahneden doğmuştur?',
 'Köke adını veren sahne, çiftçinin saban demiriyle toprağı yarışıdır. İbn Fâris, kökün iki aslı olduğunu söyler: biri yarmak, öbürü kurtuluş ve bekâ. Cebel ise bu iki aslı tek bir resimde toplar: kuruluk veya sertlik yüzünden bütün bir cisimde açılan yarık (toprakta, dudakta, başta) bir geçit açar ve açılan geçitten içeri girilip öbür tarafa geçilebilir. Araplar zaferi ve kurtuluşu "engeli aşıp karşıya geçmek" diye düşündükleri için ("fâze", "fetih" böyledir) aynı kökü kurtuluş için de kullanmışlardır. Kısacası resim şudur: toprak yarılır, yol açılır, engeli aşan karşıya geçer, kurtulur.',
 'imge', 'Mekâyîs; Cebel'))
B.append(blok('Bu tek sahneden hangi anlamlar dallanır?',
 'Kök iki dala ayrılır. Birinci dal yarmaktır: toprağı sürmek (felh); toprağı süren çiftçi (fellâh), çiftçilik işi (filâhat); alt dudağı yarık olan kimse (eflah) ve ayakta, dudakta görülen çatlaklar (fulûh). Cahiliye şairi Antere bu yüzden "el-Felhâ" diye anılırdı. İkinci dal kurtuluş ve bekâdır: murâda ermek, bir sıkıntıdan kurtulmak (felâh, iflâh); hayırda kalıcı olmak; hattâ sahûr yemeği, çünkü orucun gücü onunla bâkî kalır. Kamus yarmanın iki mecâzî hâlini de kaydeder: hile ve bahş (alıcıları fiyat yükseltmeye teşvik için pazarlıkta yapay artırma).',
 'turetme', 'esas_manalar; Mekâyîs; Kamus'))
B.append(blok('Kur\'ân\'da felâh hangi dört kalıpla anlatılır?',
 """Bu kök Kur'ân'da kırk yerde geçer ve kırkının da faili insandır; "Allah felâh verir" diye bir cümle yoktur, felâh her yerde bir kimsenin bulduğu veya bulamadığı şeydir. Kırk geçiş dört kalıba ayrılır; her kalıp ayrı bir suâle cevap verir:
• "Müflihûn" (felâh bulanlar), on üç yerde: kimin felâh bulduğunu söyler.
• "Lâ yuflihu / lâ yuflihûn / len tuflihû" (felâh bulmaz), on iki yerde: kimin felâh bulamayacağını söyler.
• "Le'allekum tuflihûn" (umulur ki felâh bulasınız), on bir yerde: felâh için ne yapılacağını söyler.
• "Kad eflaha" (felâh bulmuştur), dört yerde: sonucu müjdeler.""",
 'kuran', 'kuran; morfoloji'))
B.append(blok('Kur\'ân\'a göre felâh bulanlar kimlerdir ve bu hâle hangi şartla ulaşırlar?',
 """On yedi âyet bu suâle cevap verir. Cevaplar şartlarına göre dizilince görülür ki Kur'ân felâhı soya, söze veya unvana bağlamaz; hepsi bir iş, bir tutum veya bir arınmaya bağlıdır:
• Rablerinden gelen hidayet üzere olanlar: 2:5, 31:5; müminler: 23:1.
• Hayra çağıran, iyiliği emredip kötülükten men eden topluluk: 3:104.
• Âhiret tartısı ağır gelenler: 7:8, 23:102.
• Peygamber'e inanıp ona saygı gösteren, ona yardım eden ve ona indirilen nura uyanlar: 7:157.
• Mal ve canla cihâd edenler: 9:88.
• Allah ve Resûlü'ne hüküm için çağrılınca "işittik, itaat ettik" diyenler: 24:51.
• Akrabaya, yoksula, yolda kalmışa hakkını verenler: 30:38.
• Nefsin cimriliğinden korunanlar: 59:9 (hicret edenleri kendilerine tercih edenler), 64:16 (infak edenler).
• Allah ve Resûlü'ne düşman olanlarla, babaları ve oğulları bile olsa dostluk kurmayanlar, yani "Allah'ın tarafı": 58:22.
• Nefsini arıtanlar: 87:14, 91:9.
• Tevbe edip iman eden ve iyi iş yapan: 28:67; burada felâh kesin değil, "olması umulur" (asâ) denir.""",
 'hikmet', 'kuran'))
B.append(blok('Kur\'ân\'a göre kimler felâh bulamaz ve bunun sebebi nedir?',
 """On iki âyet felâhı nefyeder ve nefyin çevresinde dört sebep kümelenir:
• Zulüm: 6:21 ve 10:17 "Allah'a karşı yalan uyduran yahut âyetlerini yalanlayandan daha zâlim kim vardır?" suâlini "felâh bulmaz" ile bitirir (6:21 zâlimler, 10:17 mücrimler). Aynı hüküm 6:135'te yurdun âkıbeti kimin lehine olacak diye sorulurken, 28:37'de Mûsâ'nın hidayeti kimin getirdiğini söylerken, 12:23'te Yûsuf'un efendisinin hanımının teklifini reddederken geçer.
• Allah'a karşı yalan uydurmak: 10:69 ve 16:116; ikincisi dilin uydurduğuna "bu helâl, bu haram" demeyi bu yalanın içine sokar.
• İnkâr: 23:117 (delilsiz başka ilâha yalvaran), 28:82 (Kârûn'un yerinde olmayı bir gün önce temenni edenler, onun yere geçirildiğini görünce "demek ki kâfirler felâh bulmazmış" derler).
• Sihir: 10:77 ve 20:69 (sihirbaz nereye varsa felâh bulmaz).
• Bir de 18:20'deki istisna vardır: Ashâb-ı Kehf'e "sizi dinlerine çevirirlerse ebediyyen felâh bulamazsınız" denir.
Netice: nefiy hep Allah'a karşı yalan, haksızlık, inkâr ve sahte güç etrafındadır.""",
 'hikmet', 'kuran'))
B.append(blok('"Umulur ki felâh bulasınız" (le\'allekum tüflihûn) cümlesi hangi emirlerin ardından gelir?',
 """On bir âyet bu cümleyle biter; her birinin başında bir emir vardır ve felâh bu emrin umulan sonucu olarak anılır, vaat olarak değil:
• Allah'tan korkmak (ittekû): 2:189 (evlere kapılarından girmek), 3:130 (kat kat faiz yememek), 3:200 (sabır, sebat, uyanıklık), 5:35 (O'na yaklaşmaya yol aramak, cihâd), 5:100 (pis ile temizin bir olmadığı).
• Haramdan uzak durmak: 5:90 (şarap, kumar, putlar ve fal okları şeytan işi pisliktir, "bunlardan uzak durun").
• Zikir ve şükür: 7:69 (Allah'ın nimetlerini hatırlayın), 8:45 (düşmanla karşılaşınca sebat edin ve Allah'ı çok anın), 62:10 (namazdan sonra yeryüzüne dağılıp Allah'ın lütfunu arayın ve çok zikredin).
• İbâdet ve hayır: 22:77 (rükû, secde, ibâdet, hayır işlemek).
• Tevbe: 24:31 (mümin kadınlara gözlerini ve namuslarını korumaları ve zinetlerini göstermemeleri anlatıldıktan sonra "hepiniz birden tevbe edin").
Altı âyet "Ey iman edenler!" hitâbıyla (3:130, 3:200, 5:35, 5:90, 8:45, 22:77), biri "Ey müminler!" hitâbıyla (24:31), biri "Ey akıl sahipleri!" hitâbıyla (5:100) başlar; geri kalanlar kavme veya genel muhataba söylenir. Beş yerde "Allah'tan korkun" emri açıkça felâhın önüne konmuştur: 2:189, 3:130, 3:200, 5:35, 5:100.""",
 'hikmet', 'kuran'))
B.append(blok('"Kad eflaha" (felâh bulmuştur) dört yerde ne müjdeler?',
 """• 23:1: "Müminler felâh bulmuştur." Sûre bu cümleyle açılır ve aynı sûre 23:102'de tartısı ağır gelenleri, 23:117'de de "kâfirler felâh bulmaz" hükmünü getirerek felâhı hem açar hem kapatır.
• 87:14: "Arınan felâh bulmuştur."
• 91:9: "Nefsini arındıran felâh bulmuştur"; âyetin devamında nefsini kötülüklere gömenin ziyan ettiği söylenir. Bu cevap, güneşe, aya, geceye, gündüze, göğe, yere ve nefse edilen yeminlerin ardından gelir.
• 20:64: Bu âyet diğerlerinden ayrılır; felâh burada galibiyet anlamındadır ve sihirbazların ağzındandır: "Bugün üstün gelen felâh bulmuştur." Aynı kıssanın 20:69 âyetinde Mûsâ'ya "sihirbaz nereye varsa felâh bulmaz" denir; yani Kur'ân aynı kelimeyi iki tarafa da söyletir ve hükmü kıssanın sonu verir.""",
 'hikmet', 'kuran'))
B.append(blok('Kur\'ân\'daki "felâh" bekâ mıdır, yoksa kurtuluş mu?',
 'Cebel\'e göre kurtuluştur. Lisân\'da "cennet ehline müflihûn denmesi, ebedî bekâya kavuştukları içindir" denmiştir ve Cebel bunu iştikak bakımından yadırgamaz (sıyrılıp kurtulma gibi). Fakat Kur\'ân\'da geçen felâhı bekâ ile tefsir etmeyi uygun bulmaz: "Yeryüzünde bulunan herkes fânîdir" (55:26) buyurulduğu için, bu kökten gelen bütün Kur\'ân terkipleri fevz ve kurtuluş mânâsındaki felâhtandır. Demek ki Kur\'ân\'da yarmak dalı hiç geçmez; yalnız kurtuluş dalı geçer.',
 'hikmet', 'Cebel'))
B.append(blok('İbn Fâris (Mekâyîs) bu köke dair ne söyler?', tem(d['mekayis'][0]['metin_tr']), '', 'Mekâyîs'))
B.append(blok('Cebel bu kökün çekirdek manasını nasıl açıklar?', tem(d['cebel']['mihveri_tr']), '', 'Cebel'))


def grup(ad, kelimeler):
    return ad, kelimeler


def kelime_blogu(sual, kaynaklar, misal=None):
    s = []
    for eser, t in kaynaklar:
        if t:
            s.append('%s: %s' % (eser, ' '.join(t) if isinstance(t, list) else t))
    if misal:
        s.append(misal)
    return blok(sual, ' '.join(s), 'sozluk', '; '.join(e for e, _ in kaynaklar))


kub = {m['madde']: m for m in d['lugat']['Kubbealtı Lügati'] if 'manalar' in m}


def kubm(madde):
    m = kub[madde]
    t = ' '.join(tem(x['tanim']) for x in m['manalar'])
    mis = []
    for x in m['manalar']:
        for a, b in x.get('misaller', []):
            mis.append('"%s" (%s)' % (a, b.replace('’den', '').replace('’dan', '')))
    return t, mis


B.append(kelime_blogu('El-felh (فَلْح) ne demektir?', [('Kamus', lug('Kamus', 'felh')), ('Vankulu', lug('Vankulu', 'felh'))]))
t, mis = kubm('FELÂH')
B.append(kelime_blogu('Felâh (فَلَاح) ne demektir, şairler onu nasıl kullanmıştır?',
 [('Vankulu', lug('Vankulu', 'Felah')), ('Kubbealtı Lügati', [t]), ('Luggat', ['; '.join(lug('Luggat', 'felâh'))])],
 'Şairlerden örnekler: ' + '; '.join(mis) + '.'))
t, mis = kubm('FELÂHAT – FİLÂHAT')
B.append(kelime_blogu('El-filâhat (فِلَاحَة) ne demektir?',
 [('Kamus', lug('Kamus', 'el-filâhat')), ('Vankulu', lug('Vankulu', 'el-filâhat')), ('Kubbealtı Lügati', [t]), ('Luggat', lug('Luggat', 'filâhat'))],
 'Ahmed Midhat Efendi şöyle kullanır: ' + mis[0] + '.'))
t, mis = kubm('İFLÂH')
B.append(kelime_blogu('İflâh (إِفْلَاح) ne demektir?',
 [('Kamus', lug('Kamus', 'iflah')), ('Kubbealtı Lügati', [t]), ('Luggat', lug('Luggat', 'iflâh'))],
 '"İflâh olmamak" deyimi, durumunu bir daha düzeltememek, içinde bulunduğu kötü durumdan kurtulamamak demektir; "iflâhını kesmek" ise gücünü tüketip karşı koyamayacak hâle getirmek demektir.'))
B.append(kelime_blogu('Fellâh (فَلَّاح) ne demektir ve neden böyle adlandırılmıştır?',
 [('Kamus', lug('Kamus', 'fellah')), ('Vankulu', lug('Vankulu', 'fellah')), ('Luggat', lug('Luggat', 'fellâh'))]))
t, mis = kubm('MÜFLİH')
B.append(kelime_blogu('Müflih (مُفْلِح) ve Felâh gibi adlar ne demektir?',
 [('Kubbealtı Lügati', [t]), ('Kamus', lug('Kamus', 'Muflih'))]))
B.append(blok('Fellâh kelimesi Arapça mıdır, yoksa başka bir dilden mi gelmiştir?',
 'Vikisözlük kökü Arapça ف-ل-ح olarak gösterir; fakat "çiftçi" anlamının Aramîceden alındığı sanılır: פלחא / ܦܠܚܐ (pallāḥā, işçi, köylü). Sebep olarak, Arapça konuşanların ekonomisinin göçebeliğe, Aramîce konuşanlarınkinin ziraate dayanması gösterilir. Bu doğruysa فَلَحَ (sürmek, yarmak) fiili isimden türemiş sayılır. EtymArab ise kökü Ana Sâmîce *PLX̣ ("yarmak, toprağı sürmek, işlemek") köküne bağlar. Vennemann, İngilizce fallow (nadasa bırakılmış toprak) ve plough (saban) ile Almanca Pflug ve pflegen kelimelerinin İbrânîce plḥ ve Arapça falaḥa ailesinden iktibas edilmiş olabileceğini söyler, fakat ses bilgisi ayrıntılarının çetin olduğunu da ekler. Kelime İngilizce, Fransızca (fellah), Almanca (Fellache), Rusça (феллах), Svahili (falahi) ve Osmanlıcaya (فلاح) geçmiştir.',
 'etimoloji', 'Vikisözlük; EtymArab'))
B.append(blok('Bu kökün Arapçadaki mânâ yelpazesi nedir?',
 'EtymArab\'ın andığı Klasik Arapça mânâ yelpazesine (BAH2008) göre bu kök şunları anlatır: toprağı işleyen, nebat yetiştiren, toprağı sürmek, ekmek; muvaffak olmak, felâh ve refah bulmak; bâkî kalmak; kesmek, yarmak, kırmak; müzâkere etmek, aracılık etmek.',
 'etimoloji', 'EtymArab'))
B.append(blok('Zemahşerî bu kökü nasıl açıklar?',
 'Zemahşerî önce bu kökün hakîkî kullanımlarını sayar. "Allah sana felâhı ve felhi vermiş olsun" der ve felhi "hayırda bâkî kalmak" diye açıklar. Bir hadîste "Her kavim, işinden bir zînet ve kendisinden bir müflihe (felâh vesîlesi) üzerindedir" buyurulur; bu söz, "Her topluluk, elindeki ile sevinir" (23:53) âyetinin mânâsındadır. "Seni Yemen fellâhlarından sayarım" denir; onlar çiftçidir, çünkü toprağı felh ederler, yani sularlar. Darb-ı meselde "demir demirle yarılır" geçer. Felh ayrıca alt dudaktaki yarıktır; yarık dudaklıya "eflah" denir. "Falan fulhus" ise koklayıp yalayan köpek demektir ve hırslı kimseye sıfat olur. Sonra mecâz bahsine geçer: "Felâhı kaçırmaktan korktuk" cümlesindeki felâh sahûr yemeğidir, çünkü orucun bekâsı onunladır.',
 'turetme', 'Zemahşerî (çeviri)'))
B.append(blok('Bu kökün müştakları ve kalıpları nelerdir?',
 'Kur\'ân\'da bu kök if\'âl (IV) bâbından gelir: fiil أَفْلَحَ, ism-i fâil مُفْلِح, masdar إِفْلَاح. Sülâsî mücerret hâlde lügatlerde şunlar görülür: فَلْح (yarmak), فَلَاح (kurtuluş), فِلَاحَة (çiftçilik) masdar ve ism-i masdar olarak; فَلَّاح (çiftçi) mübalağa kalıbında. Bunlardan إِفْلَاح ve مُفْلِح kıyâsî, diğerleri semâî adaydır.',
 'kalip', 'mustak_kanit; kuran'))
B.append(blok('Bu kök hangi sınıftandır ve nasıl söylenir?',
 'Sâlim köktür (hiçbir harfi illetli veya hemzeli değildir). Harfleri ف (dudak mahrecli), ل ve ح\'dır. Kur\'ân\'da kırk geçişin yirmi yedisi fiil, on üçü isimdir. Türkçe fiil karşılığı "başarmak"tır.',
 'kalip', 'sinif; ses; tur_kuran'))
json.dump({'kok': K, 'baslik_suali': 'Felâh ile fellâh aynı kökten midir? (ف-ل-ح)', 'bloklar': B}, open(HERE / 'suallesmis' / (K + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(B))
