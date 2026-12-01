import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import kok_sayfasi_yaz as K

d = K.kok_json('دكك')
B = []
def ekle(sual, cevap, kaynak): B.append(dict(sual=sual, cevap=cevap.strip(), kaynak=kaynak))

ekle('Bu kök hangi sahneden doğmuştur?',
 'Köke adını veren sahne, yüksekçe bir şeyin üstüne şiddetle bastırılıp çökertilmesi ve yüzünün etrafıyla bir hâle getirilmesidir. Cebel kökün çekirdeğini şöyle tarif eder: birbirine kenetlenmiş, tümsek veya yüksekçe bir şey üzerine, derine çöküp içiçe geçinceye ve yüzü etrafıyla müsavi hâle gelinceye kadar şiddetle bastırmak. İbn Fâris ise kökün iki aslı olduğunu söyler: biri alçalmak ve yayılıp düzleşmek (dükkân, düz yer, hörgücü olmayan deve); öbürü dövmek ve ezmek ki bunu «dak» (دقّ) kökündeki kaf (ق) yerine kâf (ك) geçmiş bir harf değişimine yakın sayar. Kısacası resim şudur: yüksek olan ezilir, çöker, yere yatar ve etrafıyla bir olur.',
 'Mekâyîs; Cebel')

ekle('Bu tek sahneden hangi anlamlar dallanır?',
 'Kök üç dala ayrılır. Birinci dal düzlemektir: düz ve hemvar kumluk (dekk, dekket); yere yakın alçak dağ (dukk); sırtı yassı olan at ve hörgücü olmayan deve; çukuru ve kuyuyu toprakla doldurup yeri düzeltmek; meyyitin üzerine toprak atıp örtmek; kapı önünde oturmak için yapılmış sedir ve seki, yani dükkân (dekket) ve onun çoğulu dekâkîn. İkinci dal yıkmak ve ezmektir: duvarı yıkıp ufak ufak etmek, dövmek, hastalığın kişiyi yere serip zayıf düşürmesi (dükke: hasta oldu). Üçüncü dal kuvvet ve ağırlıktır: yere şiddetle basan adam (midekk), işe kavî câriye (emetün midekke), tam bir yıl (havlün dekîk). Zemahşerî bu üçüncü daldan hayvanı yürüyüşle yormak, atların üst üste yığılması gibi kullanımları mecâz olarak ayrıca kaydeder.',
 'esas_manalar; Mekâyîs; Kamus; Cebel; Zemahşerî')

ekle('Kur\'ân\'daki «dekk» yıkmak mıdır, düzlemek midir?',
 'Cebel\'e göre bunlar aynı mananın iki yüzüdür: şiddetle bastırılan yüksek şey çöker ve yüzü etrafıyla bir olur; çökme ile düzleşme tek hâdisedir. Cebel, Hâkka 14\'teki «dağlar kaldırılıp tek bir çarpışla un ufak edilip dümdüz edildiğinde» âyetini ve Fecr 21\'i bu manada okur; A\'râf 143\'teki «cealehû dekkan» ifadesini mef\'ûl (medkûk, yani yıkılıp düzlenmiş) mânâsında alır; Kehf 98\'deki «cealehû dekkâe» ise dümdüz edilmiş demektir. Vankulu A\'râf 143\'teki «dekkan» için üç ihtimal sayar: dukûk (düz yerler) olabilir; masdar olabilir, takdir «dekkehû dekkan»dır; yahut «zâ dekkin» (yıkılmış olan) demektir. Bazılarının bunu med ile «dekkâe» okuduğunu, bu durumda «arz» kelimesini takdir etmek gerektiğini de ekler, çünkü «cebel» müzekker olduğu için «dekkâe» ona sıfat olamaz. Ahfeş de «dekk yerin kendisidir» demiştir.',
 'Cebel; Vankulu')

ekle('İbn Fâris (Mekâyîs) bu köke dair ne söyler?', K.temiz(d['mekayis'][0]['metin_tr']), 'Mekâyîs')

ekle('Cebel bu kökün çekirdek manasını nasıl açıklar?', K.temiz(d['cebel']['mihveri_tr']), 'Cebel')

def lugat(sual, kelime, eserler=None):
    t, k = K.lugat_paragrafi(d, kelime, eserler)
    assert t, kelime
    return t, k

t, k = lugat('', 'دَكّ', ['Kamus', 'Vankulu'])
ekle('Ed-dekk (دَكّ) ne demektir?', t, k)
t, k = lugat('', 'دُكّ')
ekle('Ed-dukk (دُكّ) ne demektir?', t, k)
t, k = lugat('', 'دُكُوك')
t = t.replace('dedi, takdirinde,', 'dedi, أَيْ جَعَلَهُ أَرْضًا دَكَّاءَ takdirinde,')
assert 'أَرْضًا' in t
ekle('Ed-dukûk (دُكُوك) ne demektir?', t, k)
t, k = lugat('', 'دَكَّة')
ekle('Ed-dekket (دَكَّة) ne demektir?', t, k)
t, k = lugat('', 'مِدَكّ')
ekle('El-midekk (مِدَكّ) ne demektir?', t, k)
t, k = lugat('', 'دَكَاكِين')
ekle('Ed-dekâkîn (دَكَاكِين) ne demektir?', t + ' Cevdet Paşa şöyle kullanır: «… emsâlinde müddet-i icârenin beyânıyle menfaat mâlûm olur».', k)

ekle('Dükkân kelimesi Arapça mıdır, yoksa başka bir dilden mi gelmiştir?',
 'Vikisözlük\'ün kayıtlarında şunlar geçer: Arapça دُكَّان (dükkân) Aramîce ܕܘܼܟܵܢܵܐ / דּוּכָּנָא (dukkānā, «kürsü, sedir») kelimesinden alınmıştır; o da Akadca takkannu, dakkannu, dukkannu («kürsü, sedir, bank; niş, yatak odası, hususî oda») kelimesinden, en sonda Sümercedeki daggan («oda, kapı yahut kapı çerçevesi, duvarda niş») kelimesinden gelir; İbrânîcedeki karşılığı דּוּכָן (dukhán)dır. Başka bir kayıtta İbrânîce דיכא («ezmek») ile karşılaştırma yapılır. Bir biçimin دُكَّان\'dan değişmiş olduğu ve ayrıca دَكَّ («yere vurup ezmek») ile karıştığı; bir alet isminin de دَكَّ («bastırmak») fiilinden yapıldığı söylenir. Vikisözlük ayrıca Bengalce ঢাকা (Dhaka) şehir adı için bir alıntı kaydı verir; bunun kökle ilgisi yoktur, yazım benzerliğidir. Mekâyîs ise dükkânı bu kökün birinci aslı olan «alçalmak ve yayılıp düzleşmek» altında sayar. İki kaynak yan yana durur: biri kelimeyi dışarıdan alınmış, öbürü kökün içinden sayar.',
 'Vikisözlük; Mekâyîs')

ekle('Bu kökün Arapçadaki mânâ yelpazesi nedir?',
 'EtymArab\'ın andığı Klasik Arapça mânâ yelpazesine (BAH2008) göre bu kök şunları anlatır: yıkmak, yerle bir etmek, düzlemek, düz kum tepeleri, alçak çamur setleri, kısa ve tıknaz atlar, hörgüçsüz deve, iri yapılı ve gürbüz olmak; bir çukuru toprakla doldurmak; zayıflatmak, zelil kılmak.',
 'EtymArab')

ekle('Zemahşerî bu kökü nasıl açıklar?',
 'Zemahşerî önce bu kökün hakîkî kullanımlarını sayar. «Dekektühû» (onu dövdüm) «dakaktühû» demektir; kuyuyu dekk etmek onu toprakla doldurup kapatmaktır. «Cemelün edekk» ve «nâkatün dekkâ\'» hörgücü olmayan deve ve dişi devedir; «indekke\'s-senâm» hörgücün sırtın üzerine yayılıp yatması demektir. «Dekdâk» yere yapışıp birikmiş kumdur: «Yere yapışmış bir kum yığınına konakladık» denir. Sonra mecâz bahsine geçer: «Dekkehü\'l-maraz» hastalık onu çökertti demektir; «racülün midekk» yere şiddetle basan adamdır; «emetün midekke» işe kavî câriyedir; «dekke\'d-dâbbe» hayvanı yürüyüşle yordu, «dekke\'l-mer\'e» kadını cimâda yordu demektir; «tedâkket aleyhim\'l-hayl» ise atlar üst üste üzerlerine yığıldı demektir.',
 'Zemahşerî (çeviri)')

ekle('Bu kökün müştakları ve kalıpları nelerdir?',
 'Kur\'ân\'da bu kök sülâsî mücerred bâbtan gelir. Masdar دَكّ (دَكًّا biçimiyle üç geçiş; ilki 7:143), ism-i tafdîl müennesi دَكَّاء (18:98), ism-i merre دَكَّة (69:14, «bir defalık ezme») isimlerdir; iki fiil ise mâzî meçhuldür: دُكَّتَا (69:14) ve دُكَّتِ (89:21). Lügatlerde ayrıca şunlar görülür: masdar ve isim olarak دَكّ ve دُكّ (iri yumru şey; alçak dağ), çoğul دُكُوك, düz kumluk ve sedir manasında دَكَّة, yere berk basan kimse için âlet kalıbında مِدَكّ ve dükkânlar manasında çoğul دَكَاكِين. Bunlardan yalnız مِدَكّ kıyâsî, diğerleri semâî adaydır.',
 'mustak_kanit; kuran')

ekle('Bu kök hangi sınıftandır ve nasıl söylenir?',
 'Muzâ\'af köktür (ikinci ve üçüncü harfi aynı olan, şeddeli okunan kök). Harfleri د (dil mahrecli), ك ve ك\'dır. Kur\'ân\'da yedi geçişin ikisi fiil, beşi isimdir. Türkçe fiil karşılığı «ezmek»tir.',
 'sinif; ses; tur_kuran')

n = K.yaz(dict(kok='دكك', baslik_suali='Dekk ile dükkân aynı kökten midir? (د-ك-ك)', bloklar=B))
print(n)
