import HesapUzayi

set_option linter.deprecated false

namespace HesapUzayi

def Erisilir (sinir : Nat) (baslangic hedef : List Nat) : Prop :=
  ∃ kalan, Ulasilir sinir hedef kalan baslangic

theorem ulasilir_hedef_kuculur (sinir : Nat) (buyukHedef kucukHedef : List Nat)
    (kapsama : ∀ istenen, istenen ∈ kucukHedef → istenen ∈ buyukHedef)
    (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir buyukHedef kalan gecmisListe) :
    Ulasilir sinir kucukHedef kalan gecmisListe := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik =>
      exact Ulasilir.tamam _ _ (fun istenen uye => tamamlik istenen (kapsama istenen uye))
  | adim kalanSayi liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      exact Ulasilir.adim _ _ islem birinci ikinci sonuc bir iki hesap ilerle

theorem ulasilir_hedef_uzar (sinir : Nat) (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    ∀ (islem : Islem) (birinci ikinci sonuc : Nat), birinci ∈ hedef → ikinci ∈ hedef →
      islemSonucu sinir islem birinci ikinci = some sonuc →
      Ulasilir sinir (hedef ++ [sonuc]) (kalan + 1) gecmisListe := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik =>
      intro islem birinci ikinci sonuc bir iki hesap
      refine Ulasilir.adim kalanSayi liste islem birinci ikinci sonuc (tamamlik _ bir) (tamamlik _ iki) hesap ?_
      apply Ulasilir.tamam
      intro istenen uye
      rcases List.mem_append.mp uye with eski | yeni
      · exact List.mem_append_left _ (tamamlik _ eski)
      · exact List.mem_append_right _ yeni
  | adim kalanSayi liste islemEski birinciEski ikinciEski sonucEski birEski ikiEski hesapEski _ ilerle =>
      intro islem birinci ikinci sonuc bir iki hesap
      exact Ulasilir.adim _ _ islemEski birinciEski ikinciEski sonucEski birEski ikiEski hesapEski
        (ilerle islem birinci ikinci sonuc bir iki hesap)

theorem ulasilir_kalan_buyur (sinir : Nat) (hedef : List Nat) (gecmisListe : List Nat) (kalan : Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    ∀ ek, Ulasilir sinir hedef (kalan + ek) gecmisListe := by
  intro ek
  induction ek with
  | zero => exact ulasim
  | succ onceki ilerle => exact ulasilir_artar _ _ _ _ ilerle

theorem ulasilir_kalan_yukselt (sinir : Nat) (hedef : List Nat) (gecmisListe : List Nat) (kalan buyuk : Nat)
    (kucuk : kalan ≤ buyuk) (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    Ulasilir sinir hedef buyuk gecmisListe := by
  obtain ⟨ek, esit⟩ := Nat.exists_eq_add_of_le kucuk
  rw [esit]
  exact ulasilir_kalan_buyur sinir hedef gecmisListe kalan ulasim ek

def GecerliPotansiyel (sinir : Nat) (baslangic : List Nat) (potansiyel : List Nat → Nat) : Prop :=
  (∀ buyuk kucuk, Erisilir sinir baslangic buyuk → (∀ istenen, istenen ∈ kucuk → istenen ∈ buyuk) →
      potansiyel kucuk ≤ potansiyel buyuk) ∧
  (∀ gecmisListe, Erisilir sinir baslangic gecmisListe →
      ∀ (islem : Islem) (birinci ikinci sonuc : Nat), birinci ∈ gecmisListe → ikinci ∈ gecmisListe →
        islemSonucu sinir islem birinci ikinci = some sonuc →
        potansiyel (gecmisListe ++ [sonuc]) ≤ potansiyel gecmisListe + 1)

theorem potansiyel_alt_siniri (sinir : Nat) (baslangic : List Nat) (potansiyel : List Nat → Nat)
    (gecerli : GecerliPotansiyel sinir baslangic potansiyel)
    (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    Erisilir sinir baslangic gecmisListe → potansiyel hedef ≤ potansiyel gecmisListe + kalan := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik =>
      intro erisim
      have kucuk := gecerli.1 liste hedef erisim tamamlik
      omega
  | adim kalanSayi liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      intro erisim
      have yeniErisim : Erisilir sinir baslangic (liste ++ [sonuc]) := by
        obtain ⟨adim, ulasimBaslangic⟩ := erisim
        exact ⟨adim + 1, ulasilir_hedef_uzar sinir liste adim baslangic ulasimBaslangic
          islem birinci ikinci sonuc bir iki hesap⟩
      have artis := gecerli.2 liste erisim islem birinci ikinci sonuc bir iki hesap
      have altSinir := ilerle yeniErisim
      omega

theorem en_kucuk_adim_var (olcut : Nat → Prop) :
    ∀ sayi, olcut sayi → ∃ enKucuk, olcut enKucuk ∧ ∀ kisa, kisa < enKucuk → ¬ olcut kisa := by
  intro sayi
  induction sayi using Nat.strongRecOn with
  | _ sayi ilerle =>
      intro deger
      rcases Classical.em (∃ kisa, kisa < sayi ∧ olcut kisa) with kucukVar | yok
      · obtain ⟨kisa, kucuk, kisaDeger⟩ := kucukVar
        exact ilerle kisa kucuk kisaDeger
      · refine ⟨sayi, deger, ?_⟩
        intro kisa kucuk kisaDeger
        exact yok ⟨kisa, kucuk, kisaDeger⟩

open Classical in
noncomputable def enAzAdimSayisi (sinir : Nat) (baslangic hedef : List Nat) : Nat :=
  if varlik : ∃ kalan, Ulasilir sinir hedef kalan baslangic then
    Classical.choose (en_kucuk_adim_var (fun kalan => Ulasilir sinir hedef kalan baslangic)
      (Classical.choose varlik) (Classical.choose_spec varlik))
  else 0

theorem en_az_adim_ozelligi (sinir : Nat) (baslangic hedef : List Nat)
    (erisim : Erisilir sinir baslangic hedef) :
    Ulasilir sinir hedef (enAzAdimSayisi sinir baslangic hedef) baslangic ∧
    ∀ kisa, kisa < enAzAdimSayisi sinir baslangic hedef → ¬ Ulasilir sinir hedef kisa baslangic := by
  have varlik : ∃ kalan, Ulasilir sinir hedef kalan baslangic := erisim
  unfold enAzAdimSayisi
  rw [dif_pos varlik]
  exact Classical.choose_spec (en_kucuk_adim_var (fun kalan => Ulasilir sinir hedef kalan baslangic)
    (Classical.choose varlik) (Classical.choose_spec varlik))

theorem en_az_adim_en_fazla (sinir : Nat) (baslangic hedef : List Nat) (kalan : Nat)
    (ulasim : Ulasilir sinir hedef kalan baslangic) :
    enAzAdimSayisi sinir baslangic hedef ≤ kalan := by
  obtain ⟨_, enKucuk⟩ := en_az_adim_ozelligi sinir baslangic hedef ⟨kalan, ulasim⟩
  rcases Nat.lt_or_ge kalan (enAzAdimSayisi sinir baslangic hedef) with kisa | uygun
  · exact absurd ulasim (enKucuk kalan kisa)
  · exact uygun

theorem en_az_adim_gecerli_potansiyeldir (sinir : Nat) (baslangic : List Nat) :
    GecerliPotansiyel sinir baslangic (enAzAdimSayisi sinir baslangic) := by
  refine ⟨?_, ?_⟩
  · intro buyuk kucuk erisimBuyuk kapsama
    obtain ⟨buyukUlasim, _⟩ := en_az_adim_ozelligi sinir baslangic buyuk erisimBuyuk
    exact en_az_adim_en_fazla sinir baslangic kucuk _
      (ulasilir_hedef_kuculur sinir buyuk kucuk kapsama _ _ buyukUlasim)
  · intro gecmisListe erisim islem birinci ikinci sonuc bir iki hesap
    obtain ⟨gecmisUlasim, _⟩ := en_az_adim_ozelligi sinir baslangic gecmisListe erisim
    exact en_az_adim_en_fazla sinir baslangic (gecmisListe ++ [sonuc]) _
      (ulasilir_hedef_uzar sinir gecmisListe _ baslangic gecmisUlasim islem birinci ikinci sonuc bir iki hesap)

theorem potansiyel_dualitesi (sinir : Nat) (baslangic hedef : List Nat) (adimSayisi : Nat)
    (ulasim : Ulasilir sinir hedef adimSayisi baslangic)
    (eksiklik : ∀ kisa, kisa < adimSayisi → ¬ Ulasilir sinir hedef kisa baslangic) :
    (∀ potansiyel, GecerliPotansiyel sinir baslangic potansiyel → potansiyel baslangic = 0 →
      potansiyel hedef ≤ adimSayisi) ∧
    (GecerliPotansiyel sinir baslangic (enAzAdimSayisi sinir baslangic) ∧
      enAzAdimSayisi sinir baslangic baslangic = 0 ∧
      enAzAdimSayisi sinir baslangic hedef = adimSayisi) := by
  have baslangicErisilir : Erisilir sinir baslangic baslangic :=
    ⟨0, Ulasilir.tamam _ _ (fun istenen uye => uye)⟩
  refine ⟨?_, en_az_adim_gecerli_potansiyeldir sinir baslangic, ?_, ?_⟩
  · intro potansiyel gecerli sifirdan
    have sinirli := potansiyel_alt_siniri sinir baslangic potansiyel gecerli hedef adimSayisi baslangic
      ulasim baslangicErisilir
    omega
  · have yukari := en_az_adim_en_fazla sinir baslangic baslangic 0
      (Ulasilir.tamam _ _ (fun istenen uye => uye))
    omega
  · have yukari := en_az_adim_en_fazla sinir baslangic hedef adimSayisi ulasim
    obtain ⟨hedefUlasim, _⟩ := en_az_adim_ozelligi sinir baslangic hedef ⟨adimSayisi, ulasim⟩
    rcases Nat.lt_or_ge (enAzAdimSayisi sinir baslangic hedef) adimSayisi with kisa | uygun
    · exact absurd hedefUlasim (eksiklik _ kisa)
    · omega

inductive IleriUlasilan (sinir : Nat) : Nat → List Nat → List Nat → Prop where
  | sifir (gecmisListe : List Nat) : IleriUlasilan sinir 0 gecmisListe gecmisListe
  | adim (adimSayisi : Nat) (gecmisListe sonListe : List Nat) (sonuc : Nat) :
      sonuc ∈ adaylar sinir gecmisListe →
      IleriUlasilan sinir adimSayisi (gecmisListe ++ [sonuc]) sonListe →
      IleriUlasilan sinir (adimSayisi + 1) gecmisListe sonListe

theorem ileri_sifir_adim (sinir : Nat) (gecmisListe sonListe : List Nat)
    (ileri : IleriUlasilan sinir 0 gecmisListe sonListe) : sonListe = gecmisListe := by
  cases ileri <;> rfl

theorem ileri_ulasilir (sinir : Nat) (hedef : List Nat) (adimSayisi : Nat) (gecmisListe sonListe : List Nat)
    (ileri : IleriUlasilan sinir adimSayisi gecmisListe sonListe) :
    (∀ istenen, istenen ∈ hedef → istenen ∈ sonListe) → Ulasilir sinir hedef adimSayisi gecmisListe := by
  induction ileri with
  | sifir liste =>
      intro tamamlik
      exact Ulasilir.tamam _ _ tamamlik
  | adim adimEski liste son sonuc uye _ ilerle =>
      intro tamamlik
      obtain ⟨birinci, ikinci, islem, bir, iki, hesap⟩ := (adaylar_iff _ _ _).mp uye
      exact Ulasilir.adim _ _ islem birinci ikinci sonuc bir iki hesap (ilerle tamamlik)

theorem ulasilir_ileri (sinir : Nat) (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    ∃ adimSayisi sonListe, adimSayisi ≤ kalan ∧ IleriUlasilan sinir adimSayisi gecmisListe sonListe ∧
      ∀ istenen, istenen ∈ hedef → istenen ∈ sonListe := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik =>
      exact ⟨0, liste, Nat.zero_le _, IleriUlasilan.sifir _, tamamlik⟩
  | adim kalanSayi liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      obtain ⟨adimSayisi, sonListe, kucuk, ileri, tamamlik⟩ := ilerle
      exact ⟨adimSayisi + 1, sonListe, Nat.succ_le_succ kucuk,
        IleriUlasilan.adim _ _ _ sonuc
          ((adaylar_iff _ _ _).mpr ⟨birinci, ikinci, islem, bir, iki, hesap⟩) ileri,
        tamamlik⟩

theorem ileri_uzat (sinir : Nat) (adimSayisi : Nat) (gecmisListe sonListe : List Nat)
    (ileri : IleriUlasilan sinir adimSayisi gecmisListe sonListe) :
    ∀ sonuc, sonuc ∈ adaylar sinir sonListe →
      IleriUlasilan sinir (adimSayisi + 1) gecmisListe (sonListe ++ [sonuc]) := by
  induction ileri with
  | sifir liste =>
      intro sonuc uye
      exact IleriUlasilan.adim _ _ _ sonuc uye (IleriUlasilan.sifir _)
  | adim adimEski liste son ara uyeAra _ ilerle =>
      intro sonuc uye
      exact IleriUlasilan.adim _ _ _ ara uyeAra (ilerle sonuc uye)

theorem ileri_son_adim (sinir : Nat) :
    ∀ (adimSayisi : Nat) (gecmisListe sonListe : List Nat),
      IleriUlasilan sinir (adimSayisi + 1) gecmisListe sonListe →
      ∃ oncekiListe sonuc, IleriUlasilan sinir adimSayisi gecmisListe oncekiListe ∧
        sonuc ∈ adaylar sinir oncekiListe ∧ sonListe = oncekiListe ++ [sonuc] := by
  intro adimSayisi
  induction adimSayisi with
  | zero =>
      intro gecmisListe sonListe ileri
      cases ileri with
      | adim _ _ _ sonuc uye alt =>
          exact ⟨_, sonuc, IleriUlasilan.sifir _, uye, ileri_sifir_adim _ _ _ alt⟩
  | succ onceki ilerle =>
      intro gecmisListe sonListe ileri
      cases ileri with
      | adim _ _ _ sonuc uye alt =>
          obtain ⟨oncekiListe, son, altIleri, sonUye, esit⟩ := ilerle _ _ alt
          exact ⟨oncekiListe, son, IleriUlasilan.adim _ _ _ sonuc uye altIleri, sonUye, esit⟩

theorem ulasilir_son_adim_indirgemesi (sinir : Nat) (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat) :
    Ulasilir sinir hedef (kalan + 1) gecmisListe ↔
      ∃ adimSayisi oncekiListe, adimSayisi ≤ kalan ∧
        IleriUlasilan sinir adimSayisi gecmisListe oncekiListe ∧
        ∃ eksikler : List Nat, eksikler.length ≤ 1 ∧
          (∀ eksik, eksik ∈ eksikler → eksik ∈ adaylar sinir oncekiListe) ∧
          ∀ istenen, istenen ∈ hedef → istenen ∈ oncekiListe ∨ istenen ∈ eksikler := by
  constructor
  · intro ulasim
    obtain ⟨adimSayisi, sonListe, kucuk, ileri, tamamlik⟩ := ulasilir_ileri _ _ _ _ ulasim
    cases adimSayisi with
    | zero =>
        have esit := ileri_sifir_adim sinir gecmisListe sonListe ileri
        refine ⟨0, gecmisListe, Nat.zero_le _, IleriUlasilan.sifir _, [], by simp, ?_, ?_⟩
        · intro eksik uye
          cases uye
        · intro istenen uye
          left
          rw [← esit]
          exact tamamlik istenen uye
    | succ onceki =>
        obtain ⟨oncekiListe, sonuc, altIleri, uye, esit⟩ :=
          ileri_son_adim sinir onceki gecmisListe sonListe ileri
        refine ⟨onceki, oncekiListe, by omega, altIleri, [sonuc], by simp, ?_, ?_⟩
        · intro eksik eksikUye
          have ayni : eksik = sonuc := by simpa using eksikUye
          rw [ayni]
          exact uye
        · intro istenen istenenUye
          have bulundu := tamamlik istenen istenenUye
          rw [esit] at bulundu
          rcases List.mem_append.mp bulundu with eski | yeni
          · exact Or.inl eski
          · exact Or.inr yeni
  · rintro ⟨adimSayisi, oncekiListe, kucuk, ileri, eksikler, uzunluk, eksikAday, kapsama⟩
    have yeterli : ∀ yeniAdim yeniListe, IleriUlasilan sinir yeniAdim gecmisListe yeniListe →
        yeniAdim ≤ kalan + 1 → (∀ istenen, istenen ∈ hedef → istenen ∈ yeniListe) →
        Ulasilir sinir hedef (kalan + 1) gecmisListe := by
      intro yeniAdim yeniListe yeniIleri sinirli yeniTamam
      exact ulasilir_kalan_yukselt sinir hedef gecmisListe yeniAdim (kalan + 1) sinirli
        (ileri_ulasilir sinir hedef yeniAdim gecmisListe yeniListe yeniIleri yeniTamam)
    cases eksikler with
    | nil =>
        refine yeterli adimSayisi oncekiListe ileri (by omega) ?_
        intro istenen uye
        rcases kapsama istenen uye with var | yok
        · exact var
        · cases yok
    | cons eksik kuyruk =>
        cases kuyruk with
        | nil =>
            refine yeterli (adimSayisi + 1) (oncekiListe ++ [eksik])
              (ileri_uzat sinir adimSayisi gecmisListe oncekiListe ileri eksik
                (eksikAday eksik (List.mem_cons_self ..)))
              (by omega) ?_
            intro istenen uye
            rcases kapsama istenen uye with var | yok
            · exact List.mem_append_left _ var
            · have ayni : istenen = eksik := by simpa using yok
              rw [ayni]
              simp
        | cons _ _ => simp at uzunluk

def carpanliToplam {Atama : Type} (atama : Atama) :
    List (Atama → Int) → List (Atama → Int) → Int
  | carpan :: carpanKalan, denklem :: denklemKalan =>
      carpan atama * denklem atama + carpanliToplam atama carpanKalan denklemKalan
  | _, _ => 0

theorem sertifika_toplami_sifir {Atama : Type} (atama : Atama) :
    ∀ (denklemler carpanlar : List (Atama → Int)),
      (∀ denklem, denklem ∈ denklemler → denklem atama = 0) →
      carpanliToplam atama carpanlar denklemler = 0 := by
  intro denklemler
  induction denklemler with
  | nil =>
      intro carpanlar _
      cases carpanlar <;> simp [carpanliToplam]
  | cons denklem kalan ilerle =>
      intro carpanlar hepsi
      cases carpanlar with
      | nil => simp [carpanliToplam]
      | cons carpan carpanKalan =>
          simp only [carpanliToplam]
          rw [hepsi denklem (List.mem_cons_self ..),
            ilerle carpanKalan (fun eleman uye => hepsi eleman (List.mem_cons_of_mem _ uye))]
          simp

theorem sertifika_cozumu_yok_eder {Atama : Type} (carpanlar denklemler : List (Atama → Int))
    (ozdeslik : ∀ atama, carpanliToplam atama carpanlar denklemler = 1) :
    ¬ ∃ atama, ∀ denklem, denklem ∈ denklemler → denklem atama = 0 := by
  rintro ⟨atama, hepsi⟩
  have sifir := sertifika_toplami_sifir atama denklemler carpanlar hepsi
  have bir := ozdeslik atama
  rw [sifir] at bir
  cases bir

def siraliEkle (sayi : Nat) : List Nat → List Nat
  | [] => [sayi]
  | bas :: kuyruk =>
      if sayi < bas then sayi :: bas :: kuyruk
      else if sayi = bas then bas :: kuyruk
      else bas :: siraliEkle sayi kuyruk

def tekAdimDurumlari (sinir : Nat) (durum : List Nat) : List (List Nat) :=
  ((adaylar sinir durum).map (fun sayi => siraliEkle sayi durum)).eraseDups

def ileriDurumlar (sinir : Nat) : Nat → List (List Nat) → List (List Nat)
  | 0, durumlar => durumlar
  | adim + 1, durumlar =>
      ileriDurumlar sinir adim
        (durumlar ++ durumlar.flatMap (tekAdimDurumlari sinir)).eraseDups

def durumSayilari (sinir : Nat) (baslangic : List Nat) (enFazla : Nat) : List Nat :=
  (List.range (enFazla + 1)).map (fun adim => (ileriDurumlar sinir adim [baslangic]).length)

def sayiliDurumlar (sinir : Nat) (baslangic : List Nat) (adim sayi : Nat) : List (List Nat) :=
  (ileriDurumlar sinir adim [baslangic]).filter (fun durum => durum.contains sayi)

def tekAdimdaUlasan (sinir : Nat) (baslangic : List Nat) (adim sayi : Nat) : Nat :=
  ((ileriDurumlar sinir adim [baslangic]).filter
    (fun durum => (tekAdimDurumlari sinir durum).any (fun yeni => yeni.contains sayi))).length

theorem birinci_misal_durum_sayilari :
    durumSayilari 1000 [1] 4 = [1, 2, 4, 12, 71] := by
  native_decide

theorem birinci_misal_on_besli_durumlar :
    sayiliDurumlar 1000 [1] 4 15 = [[1, 2, 3, 5, 15], [1, 2, 4, 15, 16]] := by
  native_decide

theorem birinci_misal_yirmi_dokuzlu_durum_yok :
    sayiliDurumlar 1000 [1] 4 29 = [] := by
  native_decide

theorem birinci_misal_bes_adim_imkansiz_kanaati :
    ((sayiliDurumlar 1000 [1] 4 15).filter
      (fun durum => (tekAdimDurumlari 1000 durum).any (fun yeni => yeni.contains 29))) = [] := by
  native_decide

theorem ikinci_misal_durum_sayilari :
    durumSayilari 1000 [2, 3] 3 = [1, 6, 35, 302] := by
  native_decide

theorem ikinci_misal_ucuncu_katman_sayisi :
    (ileriDurumlar 1000 3 [[2, 3]]).length - (ileriDurumlar 1000 2 [[2, 3]]).length = 267 := by
  native_decide

theorem ikinci_misal_iki_yuz_altmis_alti_ulasilmaz :
    sayiliDurumlar 1000 [2, 3] 3 266 = [] ∧ tekAdimdaUlasan 1000 [2, 3] 3 266 = 0 := by
  native_decide

theorem ikinci_misal_on_dort_ve_on_dokuz :
    ((ileriDurumlar 1000 3 [[2, 3]]).filter (fun durum => durum.contains 14 && durum.contains 19)).length = 0 ∧
    ((ileriDurumlar 1000 4 [[2, 3]]).filter (fun durum => durum.contains 14 && durum.contains 19)).length = 3 := by
  native_decide

def agacSonsuz : Nat := 1000000

partial def agacGevset (sinir : Nat) (fiyat : Array Nat) : Array Nat := Id.run do
  let mut yeni := fiyat
  let mut degisti := false
  for birinci in [1:sinir + 1] do
    for ikinci in [1:sinir + 1] do
      let toplam := yeni[birinci]! + yeni[ikinci]!
      if toplam < agacSonsuz then
        for islem in [Islem.topla, Islem.cikar, Islem.carp, Islem.bol] do
          match islemSonucu sinir islem birinci ikinci with
          | some sonuc =>
              if 1 + toplam < yeni[sonuc]! then
                yeni := yeni.set! sonuc (1 + toplam)
                degisti := true
          | none => pure ()
  if degisti then agacGevset sinir yeni else yeni

def agacTablosu (sinir : Nat) (baslangic : List Nat) : Array Nat :=
  agacGevset sinir
    (baslangic.foldl (fun tablo sayi => tablo.set! sayi 0) (Array.replicate (sinir + 1) agacSonsuz))

def tekPaylasim (sinir : Nat) (baslangic : List Nat) (hedef : Nat) : Nat × Nat :=
  let ilk := agacTablosu sinir baslangic
  (List.range (sinir + 1)).foldl (fun (enIyi : Nat × Nat) ortak =>
    if ortak ≥ 1 && ilk[ortak]! < agacSonsuz then
      let ikinci := agacTablosu sinir (baslangic ++ [ortak])
      let toplam := ilk[ortak]! + ikinci[hedef]!
      if toplam < enIyi.1 then (toplam, ortak) else enIyi
    else enIyi) (agacSonsuz, 0)

theorem birinci_misal_agac_fiyatlari :
    ((agacTablosu 60 [1])[15]!, (agacTablosu 60 [1])[29]!) = (7, 10) := by
  native_decide

theorem ikinci_misal_agac_fiyati :
    (agacTablosu 300 [2, 3])[266]! = 6 := by
  native_decide

theorem ikinci_misal_tek_paylasim_alti_verir_bes_vermez :
    tekPaylasim 300 [2, 3] 266 = (6, 2) := by
  native_decide

theorem ikinci_misal_sinir_milyar_katman_sayisi :
    (ileriDurumlar 1000000000 3 [[2, 3]]).length - (ileriDurumlar 1000000000 2 [[2, 3]]).length = 269 := by
  native_decide

end HesapUzayi
