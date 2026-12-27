import HesapUzayi

set_option linter.deprecated false

namespace HesapUzayi

theorem program_birlesimi (sinir : Nat) (ilkAdimlar sonAdimlar : List (Islem × Nat × Nat)) (liste : List Nat) :
    degerProgramiKos sinir (ilkAdimlar ++ sonAdimlar) liste =
      match degerProgramiKos sinir ilkAdimlar liste with
      | some ara => degerProgramiKos sinir sonAdimlar ara
      | none => none := by
  induction ilkAdimlar generalizing liste with
  | nil => simp [degerProgramiKos]
  | cons adim kalan ilerle =>
      obtain ⟨islem, birinci, ikinci⟩ := adim
      simp only [List.cons_append, degerProgramiKos]
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · rw [if_pos uyeler, if_pos uyeler]
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp
        | some sonuc => simp only; exact ilerle _
      · rw [if_neg uyeler, if_neg uyeler]

theorem program_liste_genisletme (sinir : Nat) :
    ∀ (adimlar : List (Islem × Nat × Nat)) (liste genis son : List Nat),
      (∀ x, x ∈ liste → x ∈ genis) → degerProgramiKos sinir adimlar liste = some son →
      ∃ genisSon, degerProgramiKos sinir adimlar genis = some genisSon ∧ ∀ x, x ∈ son → x ∈ genisSon := by
  intro adimlar
  induction adimlar with
  | nil =>
      intro liste genis son altKume kosu
      simp [degerProgramiKos] at kosu
      subst kosu
      exact ⟨genis, by simp [degerProgramiKos], altKume⟩
  | cons adim kalan ilerle =>
      intro liste genis son altKume kosu
      obtain ⟨islem, birinci, ikinci⟩ := adim
      unfold degerProgramiKos at kosu
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · rw [if_pos uyeler] at kosu
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp [hesap] at kosu
        | some sonuc =>
            simp only [hesap] at kosu
            have genisUyeler : birinci ∈ genis ∧ ikinci ∈ genis :=
              ⟨altKume _ uyeler.1, altKume _ uyeler.2⟩
            obtain ⟨genisSon, genisKosu, kapsam⟩ := ilerle (liste ++ [sonuc]) (genis ++ [sonuc]) son
              (by
                intro x uye
                rcases List.mem_append.mp uye with eski | yeni
                · exact List.mem_append_left _ (altKume x eski)
                · exact List.mem_append_right _ yeni) kosu
            refine ⟨genisSon, ?_, kapsam⟩
            unfold degerProgramiKos
            rw [if_pos genisUyeler]
            simp only [hesap]
            exact genisKosu
      · rw [if_neg uyeler] at kosu
        cases kosu

theorem ulasilir_buyut (sinir : Nat) (hedef : List Nat) (liste : List Nat) (kucuk : Nat) :
    ∀ (fark : Nat), Ulasilir sinir hedef kucuk liste → Ulasilir sinir hedef (kucuk + fark) liste := by
  intro fark
  induction fark with
  | zero => intro ulasim; exact ulasim
  | succ onceki ilerle =>
      intro ulasim
      exact ulasilir_artar _ _ _ _ (ilerle ulasim)

theorem ulasilir_program_esdegeri (sinir : Nat) (hedef : List Nat) (sayi : Nat) (liste : List Nat) :
    Ulasilir sinir hedef sayi liste ↔
      ∃ adimlar son, adimlar.length ≤ sayi ∧ degerProgramiKos sinir adimlar liste = some son ∧
        hedefTamam hedef son = true := by
  constructor
  · intro ulasim
    induction ulasim with
    | tamam kalan liste tamamlik =>
        exact ⟨[], liste, by simp, by simp [degerProgramiKos], (hedefTamam_iff _ _).mpr tamamlik⟩
    | adim kalan liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
        obtain ⟨adimlar, son, uzunluk, kosu, tamam⟩ := ilerle
        refine ⟨(islem, birinci, ikinci) :: adimlar, son, by simp; omega, ?_, tamam⟩
        unfold degerProgramiKos
        rw [if_pos ⟨bir, iki⟩]
        simp only [hesap]
        exact kosu
  · rintro ⟨adimlar, son, uzunluk, kosu, tamam⟩
    have temel := deger_programi_ulasilir sinir hedef adimlar liste son kosu tamam
    have esit : sayi = adimlar.length + (sayi - adimlar.length) := by omega
    rw [esit]
    exact ulasilir_buyut _ _ _ _ _ temel

theorem program_listeyi_korur (sinir : Nat) :
    ∀ (adimlar : List (Islem × Nat × Nat)) (liste son : List Nat),
      degerProgramiKos sinir adimlar liste = some son → ∀ x, x ∈ liste → x ∈ son := by
  intro adimlar
  induction adimlar with
  | nil =>
      intro liste son kosu x uye
      simp [degerProgramiKos] at kosu
      subst kosu
      exact uye
  | cons adim kalan ilerle =>
      intro liste son kosu x uye
      obtain ⟨islem, birinci, ikinci⟩ := adim
      unfold degerProgramiKos at kosu
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · rw [if_pos uyeler] at kosu
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp [hesap] at kosu
        | some sonuc =>
            simp only [hesap] at kosu
            exact ilerle _ _ kosu x (List.mem_append_left _ uye)
      · rw [if_neg uyeler] at kosu
        cases kosu

theorem hedef_tamam_buyuk_listede (hedef liste buyuk : List Nat) (tamam : hedefTamam hedef liste = true)
    (altKume : ∀ x, x ∈ liste → x ∈ buyuk) : hedefTamam hedef buyuk = true := by
  rw [hedefTamam_iff] at tamam ⊢
  intro istenen uye
  exact altKume _ (tamam istenen uye)

theorem program_ulasilirlik_birlesimi (sinir : Nat) (birinciHedef ikinciHedef : List Nat)
    (liste : List Nat) (birinciSayi ikinciSayi : Nat)
    (birinciUlasim : Ulasilir sinir birinciHedef birinciSayi liste)
    (ikinciUlasim : Ulasilir sinir ikinciHedef ikinciSayi liste) :
    Ulasilir sinir (birinciHedef ++ ikinciHedef) (birinciSayi + ikinciSayi) liste := by
  obtain ⟨birinciAdimlar, birinciSon, birinciUzunluk, birinciKosu, birinciTamam⟩ :=
    (ulasilir_program_esdegeri _ _ _ _).mp birinciUlasim
  obtain ⟨ikinciAdimlar, ikinciSon, ikinciUzunluk, ikinciKosu, ikinciTamam⟩ :=
    (ulasilir_program_esdegeri _ _ _ _).mp ikinciUlasim
  have listeKucuk : ∀ x, x ∈ liste → x ∈ birinciSon :=
    program_listeyi_korur sinir birinciAdimlar liste birinciSon birinciKosu
  obtain ⟨sonSon, sonKosu, kapsam⟩ :=
    program_liste_genisletme sinir ikinciAdimlar liste birinciSon ikinciSon listeKucuk ikinciKosu
  refine (ulasilir_program_esdegeri _ _ _ _).mpr
    ⟨birinciAdimlar ++ ikinciAdimlar, sonSon, by simp; omega, ?_, ?_⟩
  · rw [program_birlesimi, birinciKosu]
    exact sonKosu
  · have ilkKapsam : ∀ x, x ∈ birinciSon → x ∈ sonSon :=
      program_listeyi_korur sinir ikinciAdimlar birinciSon sonSon sonKosu
    rw [hedefTamam_iff]
    intro istenen uye
    rcases List.mem_append.mp uye with ilk | son
    · exact ilkKapsam _ (((hedefTamam_iff _ _).mp birinciTamam) istenen ilk)
    · exact kapsam _ (((hedefTamam_iff _ _).mp ikinciTamam) istenen son)

def adimAdaylari (sinir : Nat) (liste : List Nat) : List (Islem × Nat × Nat × Nat) :=
  liste.flatMap (fun birinci => liste.flatMap (fun ikinci =>
    [Islem.topla, Islem.cikar, Islem.carp, Islem.bol].filterMap
      (fun islem => (islemSonucu sinir islem birinci ikinci).map
        (fun sonuc => (islem, birinci, ikinci, sonuc)))))

def programAra (sinir : Nat) (hedef : List Nat) : Nat → List Nat → Option (List (Islem × Nat × Nat))
  | 0, liste => if hedefTamam hedef liste = true then some [] else none
  | yakit + 1, liste =>
      if hedefTamam hedef liste = true then some [] else
        (adimAdaylari sinir liste).findSome? (fun aday =>
          (programAra sinir hedef yakit (liste ++ [aday.2.2.2])).map
            (fun alt => (aday.1, aday.2.1, aday.2.2.1) :: alt))

theorem adim_adaylari_uyesi (sinir : Nat) (liste : List Nat) (aday : Islem × Nat × Nat × Nat) :
    aday ∈ adimAdaylari sinir liste ↔
      aday.2.1 ∈ liste ∧ aday.2.2.1 ∈ liste ∧ islemSonucu sinir aday.1 aday.2.1 aday.2.2.1 = some aday.2.2.2 := by
  obtain ⟨islem, birinci, ikinci, sonuc⟩ := aday
  unfold adimAdaylari
  simp only [List.mem_flatMap, List.mem_filterMap]
  constructor
  · rintro ⟨bir, birUye, iki, ikiUye, islem2, _, hesap⟩
    simp only [Option.map_eq_some_iff, Prod.mk.injEq] at hesap
    obtain ⟨deger, hesapDeger, esit1, esit2, esit3, esit4⟩ := hesap
    subst esit1 esit2 esit3 esit4
    exact ⟨birUye, ikiUye, hesapDeger⟩
  · rintro ⟨birUye, ikiUye, hesap⟩
    refine ⟨birinci, birUye, ikinci, ikiUye, islem, ?_, ?_⟩
    · cases islem <;> simp
    · simp [hesap]

theorem program_ara_saglam (sinir : Nat) (hedef : List Nat) :
    ∀ (yakit : Nat) (liste : List Nat) (program : List (Islem × Nat × Nat)),
      programAra sinir hedef yakit liste = some program →
      ∃ son, program.length ≤ yakit ∧ degerProgramiKos sinir program liste = some son ∧
        hedefTamam hedef son = true := by
  intro yakit
  induction yakit with
  | zero =>
      intro liste program bulundu
      unfold programAra at bulundu
      by_cases tamam : hedefTamam hedef liste = true
      · rw [if_pos tamam] at bulundu
        cases bulundu
        exact ⟨liste, by simp, by simp [degerProgramiKos], tamam⟩
      · rw [if_neg tamam] at bulundu
        cases bulundu
  | succ onceki ilerle =>
      intro liste program bulundu
      unfold programAra at bulundu
      by_cases tamam : hedefTamam hedef liste = true
      · rw [if_pos tamam] at bulundu
        cases bulundu
        exact ⟨liste, by simp, by simp [degerProgramiKos], tamam⟩
      · rw [if_neg tamam] at bulundu
        obtain ⟨aday, adayUye, adayDeger⟩ := List.exists_of_findSome?_eq_some bulundu
        simp only [Option.map_eq_some_iff] at adayDeger
        obtain ⟨alt, altBulundu, altEsit⟩ := adayDeger
        subst altEsit
        obtain ⟨son, uzunluk, kosu, tamamSon⟩ := ilerle _ _ altBulundu
        obtain ⟨birUye, ikiUye, hesap⟩ := (adim_adaylari_uyesi _ _ _).mp adayUye
        refine ⟨son, by simp; omega, ?_, tamamSon⟩
        unfold degerProgramiKos
        rw [if_pos ⟨birUye, ikiUye⟩]
        simp only [hesap]
        exact kosu

theorem program_ara_tam (sinir : Nat) (hedef : List Nat) (sayi : Nat) (liste : List Nat)
    (ulasim : Ulasilir sinir hedef sayi liste) : (programAra sinir hedef sayi liste).isSome = true := by
  induction ulasim with
  | tamam kalan liste tamamlik =>
      have tamam : hedefTamam hedef liste = true := (hedefTamam_iff _ _).mpr tamamlik
      cases kalan <;> simp [programAra, tamam]
  | adim kalan liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      unfold programAra
      by_cases tamam : hedefTamam hedef liste = true
      · rw [if_pos tamam]; rfl
      · rw [if_neg tamam]
        rw [List.findSome?_isSome_iff]
        refine ⟨(islem, birinci, ikinci, sonuc), ?_, ?_⟩
        · exact (adim_adaylari_uyesi _ _ _).mpr ⟨bir, iki, hesap⟩
        · simpa using ilerle

def enKisaProgramBul (sinir : Nat) (hedef : List Nat) (liste : List Nat) (enFazla : Nat) :
    Option (List (Islem × Nat × Nat)) :=
  (List.range (enFazla + 1)).findSome? (fun derinlik => programAra sinir hedef derinlik liste)

theorem en_kisa_program_en_azdir (sinir : Nat) (hedef : List Nat) (liste : List Nat) (enFazla : Nat)
    (program : List (Islem × Nat × Nat))
    (bulundu : enKisaProgramBul sinir hedef liste enFazla = some program) :
    (∃ son, degerProgramiKos sinir program liste = some son ∧ hedefTamam hedef son = true) ∧
    ∀ baska : List (Islem × Nat × Nat), ∀ baskaSon,
      baska.length ≤ enFazla → degerProgramiKos sinir baska liste = some baskaSon →
      hedefTamam hedef baskaSon = true → program.length ≤ baska.length := by
  unfold enKisaProgramBul at bulundu
  rw [List.findSome?_eq_some_iff] at bulundu
  obtain ⟨once, derinlik, sonra, liste_esit, bulunan, onceBos⟩ := bulundu
  have derinlikUye : derinlik ∈ List.range (enFazla + 1) := by
    have uye : derinlik ∈ once ++ derinlik :: sonra := by simp
    rw [← liste_esit] at uye
    exact uye
  obtain ⟨son, uzunluk, kosu, tamam⟩ := program_ara_saglam sinir hedef derinlik liste program bulunan
  refine ⟨⟨son, kosu, tamam⟩, ?_⟩
  intro baska baskaSon enFazlaSart baskaKosu baskaTamam
  by_cases uzunMu : program.length ≤ baska.length
  · exact uzunMu
  · exfalso
    have kisa : baska.length < program.length := by omega
    have ulasim : Ulasilir sinir hedef baska.length liste :=
      deger_programi_ulasilir sinir hedef baska liste baskaSon baskaKosu baskaTamam
    have bulunurMu := program_ara_tam sinir hedef baska.length liste ulasim
    have baskaUye : baska.length ∈ List.range (enFazla + 1) := by
      simp only [List.mem_range]; omega
    have ayriBolum : baska.length < derinlik := by omega
    have onceUye : baska.length ∈ once := by
      have rangeEsit : List.range (enFazla + 1) = once ++ derinlik :: sonra := liste_esit
      rw [rangeEsit] at baskaUye
      rcases List.mem_append.mp baskaUye with onceTarafi | sonTarafi
      · exact onceTarafi
      · exfalso
        rcases List.mem_cons.mp sonTarafi with esit | sonda
        · omega
        · have siraliListe : (List.range (enFazla + 1)).Pairwise (· < ·) :=
            List.pairwise_lt_range
          rw [rangeEsit] at siraliListe
          have ikili := List.pairwise_cons.mp (List.pairwise_append.mp siraliListe).2.1
          have kucuk := ikili.1 baska.length sonda
          omega
    have sonuc := onceBos baska.length onceUye
    rw [Option.isSome_iff_exists] at bulunurMu
    obtain ⟨baskaProgram, baskaBulundu⟩ := bulunurMu
    rw [baskaBulundu] at sonuc
    cases sonuc

def UstRakamPozitif : List Int → Prop
  | [] => False
  | [son] => 1 ≤ son
  | _ :: (ikinci :: kalan) => UstRakamPozitif (ikinci :: kalan)

def RakamlarSinirli (taban : Nat) (rakamlar : List Int) : Prop :=
  ∀ rakam, rakam ∈ rakamlar → -((taban / 2 : Nat) : Int) ≤ rakam ∧ rakam ≤ ((taban / 2 : Nat) : Int)

theorem carpim_alt_sinir (carpan deger : Int) (pozitifCarpan : 0 ≤ carpan) (birdenBuyuk : 1 ≤ deger) :
    carpan ≤ carpan * deger := by
  have fark : 0 ≤ carpan * (deger - 1) := Int.mul_nonneg pozitifCarpan (by omega)
  rw [Int.mul_sub, Int.mul_one] at fark
  omega

theorem deger_pozitif (taban : Nat) (uygun : 2 ≤ taban) :
    ∀ rakamlar : List Int, RakamlarSinirli taban rakamlar → UstRakamPozitif rakamlar →
      1 ≤ rakamlarDegeri taban rakamlar := by
  intro rakamlar
  induction rakamlar with
  | nil => intro _ ust; cases ust
  | cons ilk kalan ilerle =>
      intro sinirli ust
      cases kalan with
      | nil =>
          simp only [rakamlarDegeri, Int.mul_zero, Int.add_zero]
          exact ust
      | cons ikinci son =>
          have altSinirli : RakamlarSinirli taban (ikinci :: son) :=
            fun rakam uye => sinirli rakam (List.mem_cons_of_mem _ uye)
          have alt := ilerle altSinirli ust
          have ilkSinir := (sinirli ilk (List.mem_cons_self ..)).1
          have carpim := carpim_alt_sinir (taban : Int) (rakamlarDegeri taban (ikinci :: son))
            (by omega) alt
          simp only [rakamlarDegeri] at carpim ⊢
          omega

theorem deger_artar (taban : Nat) (uygun : 2 ≤ taban) (ilk : Int) (kalan : List Int)
    (sinirli : RakamlarSinirli taban (ilk :: kalan)) (ust : UstRakamPozitif (ilk :: kalan))
    (bosDegil : kalan ≠ []) :
    rakamlarDegeri taban kalan ≤ rakamlarDegeri taban (ilk :: kalan) := by
  cases kalan with
  | nil => exact absurd rfl bosDegil
  | cons ikinci son =>
      have altSinirli : RakamlarSinirli taban (ikinci :: son) :=
        fun rakam uye => sinirli rakam (List.mem_cons_of_mem _ uye)
      have alt := deger_pozitif taban uygun _ altSinirli ust
      have ilkSinir := (sinirli ilk (List.mem_cons_self ..)).1
      have carpim := carpim_alt_sinir ((taban : Int) - 1) (rakamlarDegeri taban (ikinci :: son))
        (by omega) alt
      have acilim : ((taban : Int) - 1) * rakamlarDegeri taban (ikinci :: son) + rakamlarDegeri taban (ikinci :: son)
          = (taban : Int) * rakamlarDegeri taban (ikinci :: son) := by
        rw [Int.sub_mul, Int.one_mul]; omega
      show rakamlarDegeri taban (ikinci :: son) ≤ ilk + (taban : Int) * rakamlarDegeri taban (ikinci :: son)
      omega

def hamleAdimlari (taban anlik : Nat) (rakam : Int) : List (Islem × Nat × Nat) :=
  (Islem.carp, anlik, taban) ::
    (if rakam = 0 then []
     else if 0 < rakam then [(Islem.topla, anlik * taban, rakam.natAbs)]
     else [(Islem.cikar, anlik * taban, rakam.natAbs)])

def acilimProgrami (taban : Nat) : List Int → List (Islem × Nat × Nat)
  | [] => []
  | [_] => []
  | ilk :: (ikinci :: kalan) =>
      acilimProgrami taban (ikinci :: kalan) ++
        hamleAdimlari taban (rakamlarDegeri taban (ikinci :: kalan)).toNat ilk

def sifirsizAdet (rakamlar : List Int) : Nat :=
  (rakamlar.filter (fun rakam => decide (rakam ≠ 0))).length

def acilimMaliyeti (rakamlar : List Int) : Nat :=
  (rakamlar.length - 1) + (sifirsizAdet rakamlar - 1)

theorem hamle_adimlari_uzunlugu (taban anlik : Nat) (rakam : Int) :
    (hamleAdimlari taban anlik rakam).length = 1 + (if rakam = 0 then 0 else 1) := by
  unfold hamleAdimlari
  by_cases sifir : rakam = 0
  · simp [sifir]
  · by_cases pozitif : 0 < rakam
    · simp [sifir, pozitif]
    · simp [sifir, pozitif]

theorem sifirsiz_adet_ekle (ilk : Int) (kalan : List Int) :
    sifirsizAdet (ilk :: kalan) = sifirsizAdet kalan + (if ilk = 0 then 0 else 1) := by
  unfold sifirsizAdet
  by_cases sifir : ilk = 0
  · simp [List.filter_cons, sifir]
  · simp [List.filter_cons, sifir]

theorem ust_pozitif_sifirsiz_var : ∀ rakamlar : List Int, UstRakamPozitif rakamlar → 1 ≤ sifirsizAdet rakamlar := by
  intro rakamlar
  induction rakamlar with
  | nil => intro ust; cases ust
  | cons ilk kalan ilerle =>
      intro ust
      cases kalan with
      | nil =>
          have sifirDegil : ilk ≠ 0 := by
            have bir : (1 : Int) ≤ ilk := ust
            omega
          rw [sifirsiz_adet_ekle]
          simp [sifirDegil, sifirsizAdet]
      | cons ikinci son =>
          have alt := ilerle ust
          rw [sifirsiz_adet_ekle]
          omega

theorem acilim_programi_uzunlugu (taban : Nat) :
    ∀ rakamlar : List Int, UstRakamPozitif rakamlar →
      (acilimProgrami taban rakamlar).length = acilimMaliyeti rakamlar := by
  intro rakamlar
  induction rakamlar with
  | nil => intro ust; cases ust
  | cons ilk kalan ilerle =>
      intro ust
      cases kalan with
      | nil =>
          have sifirDegil : ilk ≠ 0 := by
            have bir : (1 : Int) ≤ ilk := ust
            omega
          simp [acilimProgrami, acilimMaliyeti, sifirsiz_adet_ekle, sifirDegil, sifirsizAdet]
      | cons ikinci son =>
          have alt := ilerle ust
          have bir := ust_pozitif_sifirsiz_var _ ust
          have altBir := ust_pozitif_sifirsiz_var (ikinci :: son) ust
          unfold acilimProgrami
          rw [List.length_append, alt, hamle_adimlari_uzunlugu]
          unfold acilimMaliyeti
          rw [sifirsiz_adet_ekle ilk (ikinci :: son)]
          simp only [List.length_cons] at *
          by_cases sifir : ilk = 0
          · simp [sifir]; omega
          · simp [sifir]; omega

theorem evrende_dogru (sinir sayi : Nat) (alt : 1 ≤ sayi) (ust : sayi ≤ sinir) : evrendeMi sinir sayi = true := by
  unfold evrendeMi
  exact decide_eq_true ⟨alt, ust⟩

theorem hamle_dogru (sinir taban anlik : Nat) (rakam : Int) (liste : List Nat)
    (anlikUye : anlik ∈ liste) (tabanUye : taban ∈ liste)
    (rakamUye : rakam ≠ 0 → rakam.natAbs ∈ liste)
    (carpimAlt : 1 ≤ anlik * taban) (carpimUst : anlik * taban ≤ sinir)
    (sonucAlt : 1 ≤ ((anlik * taban : Nat) : Int) + rakam)
    (sonucUst : ((anlik * taban : Nat) : Int) + rakam ≤ (sinir : Int)) :
    ∃ son, degerProgramiKos sinir (hamleAdimlari taban anlik rakam) liste = some son ∧
      (((anlik * taban : Nat) : Int) + rakam).toNat ∈ son ∧ ∀ x, x ∈ liste → x ∈ son := by
  have carpimEvren : evrendeMi sinir (anlik * taban) = true := evrende_dogru _ _ carpimAlt carpimUst
  have carpimDeger : islemSonucu sinir Islem.carp anlik taban = some (anlik * taban) := by
    simp [islemSonucu, carpimEvren]
  unfold hamleAdimlari
  generalize anlik * taban = carpim at *
  by_cases sifir : rakam = 0
  · subst sifir
    refine ⟨liste ++ [carpim], ?_, ?_, fun x uye => List.mem_append_left _ uye⟩
    · simp [hamleAdimlari, degerProgramiKos, anlikUye, tabanUye, carpimDeger]
    · have esit : ((carpim : Int) + 0).toNat = carpim := by omega
      rw [esit]
      simp
  · by_cases pozitif : 0 < rakam
    · have mutlak : ((rakam.natAbs : Nat) : Int) = rakam := Int.natAbs_of_nonneg (by omega)
      have toplamEvren : evrendeMi sinir (carpim + rakam.natAbs) = true := by
        apply evrende_dogru
        · omega
        · omega
      have toplamDeger : islemSonucu sinir Islem.topla carpim rakam.natAbs
          = some (carpim + rakam.natAbs) := by
        simp [islemSonucu, toplamEvren]
      have mutlakUye := rakamUye sifir
      refine ⟨liste ++ [carpim] ++ [carpim + rakam.natAbs], ?_, ?_, ?_⟩
      · simp [hamleAdimlari, sifir, pozitif, degerProgramiKos, anlikUye, tabanUye, carpimDeger,
          mutlakUye, toplamDeger]
      · have esit : ((carpim : Int) + rakam).toNat = carpim + rakam.natAbs := by omega
        rw [esit]
        simp
      · intro x uye
        exact List.mem_append_left _ (List.mem_append_left _ uye)
    · have negatif : rakam < 0 := by omega
      have mutlak : ((rakam.natAbs : Nat) : Int) = -rakam := by omega
      have kucuk : rakam.natAbs < carpim := by omega
      have fark : carpim - rakam.natAbs = ((carpim : Int) + rakam).toNat := by omega
      have farkEvren : evrendeMi sinir (carpim - rakam.natAbs) = true := by
        apply evrende_dogru
        · omega
        · omega
      have farkDeger : islemSonucu sinir Islem.cikar carpim rakam.natAbs
          = some (carpim - rakam.natAbs) := by
        simp [islemSonucu, kucuk, farkEvren]
      have mutlakUye := rakamUye sifir
      refine ⟨liste ++ [carpim] ++ [carpim - rakam.natAbs], ?_, ?_, ?_⟩
      · simp [hamleAdimlari, sifir, pozitif, degerProgramiKos, anlikUye, tabanUye, carpimDeger,
          mutlakUye, farkDeger]
      · rw [← fark]
        simp
      · intro x uye
        exact List.mem_append_left _ (List.mem_append_left _ uye)

theorem acilim_dogru (sinir taban : Nat) (uygun : 2 ≤ taban) :
    ∀ rakamlar : List Int, RakamlarSinirli taban rakamlar → UstRakamPozitif rakamlar →
      rakamlarDegeri taban rakamlar + ((taban / 2 : Nat) : Int) ≤ (sinir : Int) →
      ∀ liste : List Nat, taban ∈ liste →
        (∀ rakam, rakam ∈ rakamlar → rakam ≠ 0 → rakam.natAbs ∈ liste) →
        ∃ son, degerProgramiKos sinir (acilimProgrami taban rakamlar) liste = some son ∧
          (rakamlarDegeri taban rakamlar).toNat ∈ son ∧ ∀ x, x ∈ liste → x ∈ son := by
  intro rakamlar
  induction rakamlar with
  | nil => intro _ ust; cases ust
  | cons ilk kalan ilerle =>
      intro sinirli ust duvar liste tabanUye rakamUye
      cases kalan with
      | nil =>
          have bir : (1 : Int) ≤ ilk := ust
          have sifirDegil : ilk ≠ 0 := by omega
          refine ⟨liste, by simp [acilimProgrami, degerProgramiKos], ?_, fun x uye => uye⟩
          have esit : (rakamlarDegeri taban [ilk]).toNat = ilk.natAbs := by
            simp only [rakamlarDegeri, Int.mul_zero, Int.add_zero]
            omega
          rw [esit]
          exact rakamUye ilk (List.mem_cons_self ..) sifirDegil
      | cons ikinci son =>
          have altSinirli : RakamlarSinirli taban (ikinci :: son) :=
            fun rakam uye => sinirli rakam (List.mem_cons_of_mem _ uye)
          have altUst : UstRakamPozitif (ikinci :: son) := ust
          have altPozitif := deger_pozitif taban uygun _ altSinirli altUst
          have artis := deger_artar taban uygun ilk (ikinci :: son) sinirli ust (by simp)
          obtain ⟨birinciSon, birinciKosu, birinciUye, birinciKapsam⟩ :=
            ilerle altSinirli altUst (by omega) liste tabanUye
              (fun rakam uye sifirDegil => rakamUye rakam (List.mem_cons_of_mem _ uye) sifirDegil)
          have anlikEsit : ((rakamlarDegeri taban (ikinci :: son)).toNat : Int)
              = rakamlarDegeri taban (ikinci :: son) := by omega
          have carpimEsit : (((rakamlarDegeri taban (ikinci :: son)).toNat * taban : Nat) : Int)
              = (taban : Int) * rakamlarDegeri taban (ikinci :: son) := by
            rw [Int.natCast_mul, anlikEsit, Int.mul_comm]
          have degerEsit : rakamlarDegeri taban (ilk :: ikinci :: son)
              = ilk + (taban : Int) * rakamlarDegeri taban (ikinci :: son) := rfl
          have ilkSinir := sinirli ilk (List.mem_cons_self ..)
          have buyuk := carpim_alt_sinir (taban : Int) (rakamlarDegeri taban (ikinci :: son))
            (by omega) altPozitif
          have tabanKucuk : ((taban / 2 : Nat) : Int) ≤ (taban : Int) := by omega
          have ustDeger := deger_pozitif taban uygun _ sinirli ust
          obtain ⟨ikinciSon, ikinciKosu, ikinciUye, ikinciKapsam⟩ :=
            hamle_dogru sinir taban (rakamlarDegeri taban (ikinci :: son)).toNat ilk birinciSon
              (by
                have uye := birinciUye
                exact uye)
              (birinciKapsam taban tabanUye)
              (fun sifirDegil => birinciKapsam _ (rakamUye ilk (List.mem_cons_self ..) sifirDegil))
              (by
                have bir : (1 : Int) ≤ (((rakamlarDegeri taban (ikinci :: son)).toNat * taban : Nat) : Int) := by
                  rw [carpimEsit]; omega
                omega)
              (by
                have ust2 : (((rakamlarDegeri taban (ikinci :: son)).toNat * taban : Nat) : Int) ≤ (sinir : Int) := by
                  rw [carpimEsit]; omega
                omega)
              (by rw [carpimEsit]; rw [degerEsit] at ustDeger; omega)
              (by rw [carpimEsit]; rw [degerEsit] at duvar; omega)
          refine ⟨ikinciSon, ?_, ?_, fun x uye => ikinciKapsam x (birinciKapsam x uye)⟩
          · unfold acilimProgrami
            rw [program_birlesimi, birinciKosu]
            exact ikinciKosu
          · rw [carpimEsit] at ikinciUye
            rw [degerEsit]
            have esitDeger : (taban : Int) * rakamlarDegeri taban (ikinci :: son) + ilk
                = ilk + (taban : Int) * rakamlarDegeri taban (ikinci :: son) := Int.add_comm _ _
            rw [esitDeger] at ikinciUye
            exact ikinciUye

theorem dengeli_bos_degil (taban : Nat) (uygun : 2 ≤ taban) (sayi : Nat) (pozitif : 1 ≤ sayi) :
    ∃ ilk kalan, dengeliRakamlar taban uygun sayi = ilk :: kalan := by
  cases sayi with
  | zero => omega
  | succ onceki =>
      rw [dengeliRakamlar]
      by_cases kosul : (onceki + 1) % taban ≤ enBuyukRakam taban
      · rw [if_pos kosul]; exact ⟨_, _, rfl⟩
      · rw [if_neg kosul]; exact ⟨_, _, rfl⟩

theorem dengeli_ust_pozitif (taban : Nat) (uygun : 2 ≤ taban) :
    ∀ sayi, 1 ≤ sayi → UstRakamPozitif (dengeliRakamlar taban uygun sayi) := by
  intro sayi
  induction sayi using Nat.strongRecOn with
  | _ sayi ilerle =>
      cases sayi with
      | zero => intro h; omega
      | succ onceki =>
          intro _
          have bolme := Nat.div_add_mod (onceki + 1) taban
          have kalanSinir := Nat.mod_lt (onceki + 1) (by omega : taban > 0)
          rw [dengeliRakamlar]
          by_cases kosul : (onceki + 1) % taban ≤ enBuyukRakam taban
          · rw [if_pos kosul]
            have kucuk : (onceki + 1) / taban < onceki + 1 := Nat.div_lt_self (by omega) (by omega)
            cases bolum : (onceki + 1) / taban with
            | zero =>
                rw [bolum] at bolme
                have kalanEsit : (onceki + 1) % taban = onceki + 1 := by omega
                simp only [dengeliRakamlar, kalanEsit]
                show (1 : Int) ≤ ((onceki + 1 : Nat) : Int)
                omega
            | succ yeniBolum =>
                rw [bolum] at kucuk
                have ih := ilerle (yeniBolum + 1) kucuk (by omega)
                obtain ⟨ilk, kalan, esit⟩ := dengeli_bos_degil taban uygun (yeniBolum + 1) (by omega)
                rw [esit] at ih ⊢
                exact ih
          · rw [if_neg kosul]
            unfold enBuyukRakam at kosul
            have ucTaban : 3 ≤ taban := by omega
            have carpim : 3 * ((onceki + 1) / taban) ≤ taban * ((onceki + 1) / taban) :=
              Nat.mul_le_mul_right _ ucTaban
            have kucuk : (onceki + 1) / taban + 1 < onceki + 1 := by omega
            have ih := ilerle _ kucuk (by omega)
            obtain ⟨ilk, kalan, esit⟩ := dengeli_bos_degil taban uygun ((onceki + 1) / taban + 1) (by omega)
            rw [esit] at ih ⊢
            exact ih

theorem dengeli_rakamlar_sinirli (taban : Nat) (uygun : 2 ≤ taban) (sayi : Nat) :
    RakamlarSinirli taban (dengeliRakamlar taban uygun sayi) := by
  intro rakam uye
  obtain ⟨_, sinirlar⟩ := dengeli_acilim_varligi taban uygun sayi
  have sinir := sinirlar rakam uye
  constructor <;> omega

theorem oz_eksen_yuvali_uretim (sinir taban : Nat) (uygun : 2 ≤ taban) (sayi : Nat) (pozitif : 1 ≤ sayi)
    (duvar : sayi + taban / 2 ≤ sinir) (liste : List Nat) (tabanUye : taban ∈ liste)
    (rakamUye : ∀ rakam, rakam ∈ dengeliRakamlar taban uygun sayi → rakam ≠ 0 → rakam.natAbs ∈ liste) :
    ∃ son, degerProgramiKos sinir (acilimProgrami taban (dengeliRakamlar taban uygun sayi)) liste = some son ∧
      sayi ∈ son ∧ (∀ x, x ∈ liste → x ∈ son) ∧
      (acilimProgrami taban (dengeliRakamlar taban uygun sayi)).length
        = (dengeliRakamlar taban uygun sayi).length - 1 + (sifirsizAdet (dengeliRakamlar taban uygun sayi) - 1) := by
  have ust := dengeli_ust_pozitif taban uygun sayi pozitif
  have deger := (dengeli_acilim_varligi taban uygun sayi).1
  obtain ⟨son, kosu, uye, kapsam⟩ := acilim_dogru sinir taban uygun _ (dengeli_rakamlar_sinirli taban uygun sayi) ust
    (by rw [deger]; omega) liste tabanUye rakamUye
  refine ⟨son, kosu, ?_, kapsam, acilim_programi_uzunlugu taban _ ust⟩
  rw [deger] at uye
  simpa using uye

theorem coklu_hedef_acilimi (sinir taban : Nat) (uygun : 2 ≤ taban) :
    ∀ (hedefler : List Nat) (liste : List Nat),
      (∀ h, h ∈ hedefler → 1 ≤ h ∧ h + taban / 2 ≤ sinir) → taban ∈ liste →
      (∀ h, h ∈ hedefler → ∀ rakam, rakam ∈ dengeliRakamlar taban uygun h → rakam ≠ 0 → rakam.natAbs ∈ liste) →
      ∃ program son, degerProgramiKos sinir program liste = some son ∧ (∀ h, h ∈ hedefler → h ∈ son) ∧
        (∀ x, x ∈ liste → x ∈ son) ∧
        program.length = (hedefler.map (fun h => acilimMaliyeti (dengeliRakamlar taban uygun h))).sum := by
  intro hedefler
  induction hedefler with
  | nil =>
      intro liste _ _ _
      exact ⟨[], liste, by simp [degerProgramiKos], by simp, fun x uye => uye, by simp⟩
  | cons ilkHedef kalanHedefler ilerle =>
      intro liste sinirlar tabanUye rakamUye
      obtain ⟨birinciSon, birinciKosu, birinciUye, birinciKapsam, birinciUzunluk⟩ :=
        oz_eksen_yuvali_uretim sinir taban uygun ilkHedef (sinirlar ilkHedef (List.mem_cons_self ..)).1
          (sinirlar ilkHedef (List.mem_cons_self ..)).2 liste tabanUye
          (rakamUye ilkHedef (List.mem_cons_self ..))
      obtain ⟨kalanProgram, ikinciSon, ikinciKosu, ikinciUye, ikinciKapsam, ikinciUzunluk⟩ :=
        ilerle birinciSon
          (fun h uye => sinirlar h (List.mem_cons_of_mem _ uye))
          (birinciKapsam taban tabanUye)
          (fun h uye rakam rakamUyesi sifirDegil =>
            birinciKapsam _ (rakamUye h (List.mem_cons_of_mem _ uye) rakam rakamUyesi sifirDegil))
      refine ⟨acilimProgrami taban (dengeliRakamlar taban uygun ilkHedef) ++ kalanProgram, ikinciSon, ?_, ?_,
        fun x uye => ikinciKapsam x (birinciKapsam x uye), ?_⟩
      · rw [program_birlesimi, birinciKosu]
        exact ikinciKosu
      · intro h uye
        rcases List.mem_cons.mp uye with ayni | geri
        · rw [ayni]
          exact ikinciKapsam _ birinciUye
        · exact ikinciUye h geri
      · simp only [List.length_append, List.map_cons, List.sum_cons]
        rw [birinciUzunluk, ikinciUzunluk]
        unfold acilimMaliyeti
        rfl

theorem ortak_taban_maliyeti (sinir taban : Nat) (uygun : 2 ≤ taban) (hedefler : List Nat)
    (hedeflerSinirda : ∀ h, h ∈ hedefler → 1 ≤ h ∧ h + taban / 2 ≤ sinir)
    (baslangic : List Nat) (hazirlik : List (Islem × Nat × Nat)) (hazirSon : List Nat)
    (hazirlikKosu : degerProgramiKos sinir hazirlik baslangic = some hazirSon)
    (tabanHazir : taban ∈ hazirSon)
    (rakamlarHazir : ∀ h, h ∈ hedefler → ∀ rakam, rakam ∈ dengeliRakamlar taban uygun h →
      rakam ≠ 0 → rakam.natAbs ∈ hazirSon) :
    ∃ program son, degerProgramiKos sinir program baslangic = some son ∧ hedefTamam hedefler son = true ∧
      program.length = hazirlik.length +
        (hedefler.map (fun h => acilimMaliyeti (dengeliRakamlar taban uygun h))).sum := by
  obtain ⟨program, son, kosu, uyeler, _, uzunluk⟩ :=
    coklu_hedef_acilimi sinir taban uygun hedefler hazirSon hedeflerSinirda tabanHazir rakamlarHazir
  refine ⟨hazirlik ++ program, son, ?_, ?_, ?_⟩
  · rw [program_birlesimi, hazirlikKosu]
    exact kosu
  · rw [hedefTamam_iff]
    exact uyeler
  · simp [uzunluk]

def kestirmeAdimlari (us : Nat) (fark : Int) (carpan : Nat) : List (Islem × Nat × Nat) :=
  (if fark = 0 then []
   else if 0 < fark then [(Islem.topla, us, fark.natAbs)]
   else [(Islem.cikar, us, fark.natAbs)]) ++ [(Islem.bol, (us + fark).toNat, carpan)]

theorem bolme_kestirmesi (sinir us carpan istenen : Nat) (fark : Int) (liste : List Nat)
    (usUye : us ∈ liste) (carpanUye : carpan ∈ liste) (farkUye : fark ≠ 0 → fark.natAbs ∈ liste)
    (istenenPozitif : 1 ≤ istenen) (carpanPozitif : 1 ≤ carpan)
    (esitlik : ((carpan * istenen : Nat) : Int) = (us : Int) + fark)
    (ustSinir : (us : Int) + fark ≤ (sinir : Int)) :
    ∃ son, degerProgramiKos sinir (kestirmeAdimlari us fark carpan) liste = some son ∧
      istenen ∈ son ∧ (∀ x, x ∈ liste → x ∈ son) ∧ (kestirmeAdimlari us fark carpan).length ≤ 2 := by
  have bolunur : (carpan * istenen) % carpan = 0 := Nat.mul_mod_right carpan istenen
  have bolum : (carpan * istenen) / carpan = istenen := Nat.mul_div_cancel_left istenen (by omega)
  have buyukluk : istenen ≤ carpan * istenen := Nat.le_mul_of_pos_left istenen (show 0 < carpan by omega)
  have pozitifCarpim : 1 ≤ carpan * istenen := Nat.mul_pos (show 0 < carpan by omega) (show 0 < istenen by omega)
  have toNatEsit : (us + fark).toNat = carpan * istenen := by omega
  unfold kestirmeAdimlari
  rw [toNatEsit]
  generalize carpan * istenen = hedefDeger at *
  have bolmeDeger : islemSonucu sinir Islem.bol hedefDeger carpan = some istenen := by
    have evren : evrendeMi sinir istenen = true := evrende_dogru _ _ istenenPozitif (by omega)
    simp [islemSonucu, bolunur, bolum, evren]
    omega
  by_cases sifir : fark = 0
  · subst sifir
    have usEsit : us = hedefDeger := by omega
    subst usEsit
    refine ⟨liste ++ [istenen], ?_, by simp, fun x uye => List.mem_append_left _ uye, by simp⟩
    simp [degerProgramiKos, usUye, carpanUye, bolmeDeger]
  · by_cases pozitif : 0 < fark
    · have mutlak : ((fark.natAbs : Nat) : Int) = fark := Int.natAbs_of_nonneg (by omega)
      have toplamEvren : evrendeMi sinir (us + fark.natAbs) = true := evrende_dogru _ _ (by omega) (by omega)
      have toplamDeger : islemSonucu sinir Islem.topla us fark.natAbs = some (us + fark.natAbs) := by
        simp [islemSonucu, toplamEvren]
      have hedefEsit : hedefDeger = us + fark.natAbs := by omega
      subst hedefEsit
      refine ⟨liste ++ [us + fark.natAbs] ++ [istenen], ?_, by simp, fun x uye =>
        List.mem_append_left _ (List.mem_append_left _ uye), by simp [sifir, pozitif]⟩
      simp [sifir, pozitif, degerProgramiKos, usUye, farkUye sifir, toplamDeger, carpanUye, bolmeDeger]
    · have negatif : fark < 0 := by omega
      have kucuk : fark.natAbs < us := by omega
      have farkEvren : evrendeMi sinir (us - fark.natAbs) = true := evrende_dogru _ _ (by omega) (by omega)
      have farkDeger : islemSonucu sinir Islem.cikar us fark.natAbs = some (us - fark.natAbs) := by
        simp [islemSonucu, kucuk, farkEvren]
      have hedefEsit : hedefDeger = us - fark.natAbs := by omega
      subst hedefEsit
      refine ⟨liste ++ [us - fark.natAbs] ++ [istenen], ?_, by simp, fun x uye =>
        List.mem_append_left _ (List.mem_append_left _ uye), by simp [sifir, pozitif]⟩
      simp [sifir, pozitif, degerProgramiKos, usUye, farkUye sifir, farkDeger, carpanUye, bolmeDeger]

theorem tekrarli_basamak_ozdesligi (taban sabit derece : Nat) (uygun : 1 ≤ taban) :
    (taban - 1) * (sabit * geometrikToplam taban derece) + sabit = sabit * taban ^ (derece + 1) := by
  have ozdeslik := geometrik_ozdeslik (taban - 1) derece
  have tabanEsit : taban - 1 + 1 = taban := by omega
  rw [tabanEsit] at ozdeslik
  calc (taban - 1) * (sabit * geometrikToplam taban derece) + sabit
      = sabit * ((taban - 1) * geometrikToplam taban derece + 1) := by
        rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm]
    _ = sabit * taban ^ (derece + 1) := by rw [ozdeslik]

theorem ornek_289_acilimi :
    degerProgramiKos 300 (acilimProgrami 10 [-1, -1, 3]) [10, 3, 1]
      = some [10, 3, 1, 30, 29, 290, 289] := by
  decide

theorem ornek_289_maliyeti : (acilimProgrami 10 [-1, -1, 3]).length = 4 ∧ acilimMaliyeti [-1, -1, 3] = 4 := by
  decide

theorem ornek_312_acilimi :
    degerProgramiKos 400 (acilimProgrami 10 [2, 1, 3]) [10, 3, 2, 1]
      = some [10, 3, 2, 1, 30, 31, 310, 312] := by
  decide

theorem ornek_ortak_taban_toplami :
    degerProgramiKos 400
      ([(Islem.cikar, 3, 2), (Islem.topla, 3, 2), (Islem.topla, 5, 5)] ++
        acilimProgrami 10 [-1, -1, 3] ++ acilimProgrami 10 [2, 1, 3]) [2, 3]
      = some [2, 3, 1, 5, 10, 30, 29, 290, 289, 30, 31, 310, 312] ∧
    ([(Islem.cikar, 3, 2), (Islem.topla, 3, 2), (Islem.topla, 5, 5)] ++
        acilimProgrami 10 [-1, -1, 3] ++ acilimProgrami 10 [2, 1, 3]).length = 11 := by
  decide

theorem ornek_3333_normal_alti_adim : acilimMaliyeti [3, 3, 3, 3] = 6 := by decide

theorem ornek_3333_kestirmesi :
    degerProgramiKos 100000 [(Islem.carp, 10, 10), (Islem.carp, 100, 100), (Islem.cikar, 10000, 1),
      (Islem.bol, 9999, 3)] [10, 3, 1] = some [10, 3, 1, 100, 10000, 9999, 3333] := by
  decide

theorem ornek_21845_sekiz_adim :
    degerProgramiKos 100000 [(Islem.topla, 1, 1), (Islem.topla, 2, 2), (Islem.cikar, 4, 1), (Islem.carp, 4, 4),
      (Islem.carp, 16, 16), (Islem.carp, 256, 256), (Islem.cikar, 65536, 1), (Islem.bol, 65535, 3)] [1]
      = some [1, 2, 4, 3, 16, 256, 65536, 65535, 21845] := by
  decide

theorem ulasilir_liste_genisletme (sinir : Nat) (hedef : List Nat) (sayi : Nat) (liste genis : List Nat)
    (altKume : ∀ x, x ∈ liste → x ∈ genis) (ulasim : Ulasilir sinir hedef sayi liste) :
    Ulasilir sinir hedef sayi genis := by
  obtain ⟨adimlar, son, uzunluk, kosu, tamam⟩ := (ulasilir_program_esdegeri _ _ _ _).mp ulasim
  obtain ⟨genisSon, genisKosu, kapsam⟩ := program_liste_genisletme sinir adimlar liste genis son altKume kosu
  exact (ulasilir_program_esdegeri _ _ _ _).mpr
    ⟨adimlar, genisSon, uzunluk, genisKosu, hedef_tamam_buyuk_listede _ _ _ tamam kapsam⟩

theorem uzaklik_ucgen_esitsizligi (sinir : Nat) (baslangic : List Nat) (birinci ikinci sonuc a b : Nat)
    (islem : Islem)
    (birinciUlasim : Ulasilir sinir [birinci] a baslangic)
    (ikinciUlasim : Ulasilir sinir [ikinci] b baslangic)
    (hesap : islemSonucu sinir islem birinci ikinci = some sonuc) :
    Ulasilir sinir [sonuc] (a + b + 1) baslangic := by
  have birlesik := program_ulasilirlik_birlesimi sinir [birinci] [ikinci] baslangic a b birinciUlasim ikinciUlasim
  obtain ⟨adimlar, son, uzunluk, kosu, tamam⟩ := (ulasilir_program_esdegeri _ _ _ _).mp birlesik
  have tamamUyeler := (hedefTamam_iff _ _).mp tamam
  have birinciUye : birinci ∈ son := tamamUyeler birinci (by simp)
  have ikinciUye : ikinci ∈ son := tamamUyeler ikinci (by simp)
  refine (ulasilir_program_esdegeri _ _ _ _).mpr
    ⟨adimlar ++ [(islem, birinci, ikinci)], son ++ [sonuc], by simp; omega, ?_, ?_⟩
  · rw [program_birlesimi, kosu]
    simp [degerProgramiKos, birinciUye, ikinciUye, hesap]
  · rw [hedefTamam_iff]
    intro istenen uye
    simp at uye
    subst uye
    simp

theorem goreli_uzaklik_toplami (sinir : Nat) (baslangic : List Nat) (araHedef son a n : Nat)
    (araUlasim : Ulasilir sinir [araHedef] a baslangic)
    (goreliUlasim : Ulasilir sinir [son] n (baslangic ++ [araHedef])) :
    Ulasilir sinir [son] (a + n) baslangic := by
  obtain ⟨birinciAdimlar, birinciSon, birinciUzunluk, birinciKosu, birinciTamam⟩ :=
    (ulasilir_program_esdegeri _ _ _ _).mp araUlasim
  obtain ⟨ikinciAdimlar, ikinciSon, ikinciUzunluk, ikinciKosu, ikinciTamam⟩ :=
    (ulasilir_program_esdegeri _ _ _ _).mp goreliUlasim
  have araUye : araHedef ∈ birinciSon := ((hedefTamam_iff _ _).mp birinciTamam) araHedef (by simp)
  have altKume : ∀ x, x ∈ baslangic ++ [araHedef] → x ∈ birinciSon := by
    intro x uye
    rcases List.mem_append.mp uye with eski | yeni
    · exact program_listeyi_korur sinir birinciAdimlar baslangic birinciSon birinciKosu x eski
    · simp at yeni
      subst yeni
      exact araUye
  obtain ⟨sonSon, sonKosu, kapsam⟩ :=
    program_liste_genisletme sinir ikinciAdimlar _ birinciSon ikinciSon altKume ikinciKosu
  refine (ulasilir_program_esdegeri _ _ _ _).mpr
    ⟨birinciAdimlar ++ ikinciAdimlar, sonSon, by simp; omega, ?_, ?_⟩
  · rw [program_birlesimi, birinciKosu]
    exact sonKosu
  · exact hedef_tamam_buyuk_listede _ _ _ ikinciTamam kapsam

theorem goreli_uzaklik_mutlaktan_kucuk (sinir : Nat) (baslangic : List Nat) (araHedef son n : Nat)
    (mutlak : Ulasilir sinir [son] n baslangic) :
    Ulasilir sinir [son] n (baslangic ++ [araHedef]) :=
  ulasilir_liste_genisletme sinir [son] n baslangic (baslangic ++ [araHedef])
    (fun x uye => List.mem_append_left _ uye) mutlak

def OrtakCekirdekKopru (sinir : Nat) (baslangic hedef cekirdek : List Nat) : Prop :=
  (∃ kurulum son, degerProgramiKos sinir kurulum baslangic = some son ∧ hedefTamam cekirdek son = true) ∧
  ∀ istenen, istenen ∈ hedef → istenen ∈ baslangic ∨
    ∃ islem birinci ikinci, birinci ∈ cekirdek ∧ ikinci ∈ cekirdek ∧
      islemSonucu sinir islem birinci ikinci = some istenen

theorem tek_adimda_hedefler (sinir : Nat) (cekirdek : List Nat) :
    ∀ (hedefler : List Nat) (liste : List Nat),
      (∀ x, x ∈ cekirdek → x ∈ liste) →
      (∀ istenen, istenen ∈ hedefler → istenen ∈ liste ∨
        ∃ islem birinci ikinci, birinci ∈ cekirdek ∧ ikinci ∈ cekirdek ∧
          islemSonucu sinir islem birinci ikinci = some istenen) →
      ∃ program son, program.length ≤ hedefler.length ∧
        degerProgramiKos sinir program liste = some son ∧ (∀ h, h ∈ hedefler → h ∈ son) ∧
        ∀ x, x ∈ liste → x ∈ son := by
  intro hedefler
  induction hedefler with
  | nil =>
      intro liste _ _
      exact ⟨[], liste, by simp, by simp [degerProgramiKos], by simp, fun x uye => uye⟩
  | cons ilk kalan ilerle =>
      intro liste cekirdekUye sart
      rcases sart ilk (List.mem_cons_self ..) with listede | ⟨islem, birinci, ikinci, birUye, ikiUye, hesap⟩
      · obtain ⟨program, son, uzunluk, kosu, uyeler, kapsam⟩ := ilerle liste cekirdekUye
          (fun h uye => sart h (List.mem_cons_of_mem _ uye))
        refine ⟨program, son, by simp; omega, kosu, ?_, kapsam⟩
        intro h uye
        rcases List.mem_cons.mp uye with ayni | geri
        · rw [ayni]
          exact kapsam _ listede
        · exact uyeler h geri
      · obtain ⟨program, son, uzunluk, kosu, uyeler, kapsam⟩ := ilerle (liste ++ [ilk])
          (fun x uye => List.mem_append_left _ (cekirdekUye x uye))
          (by
            intro h uye
            rcases sart h (List.mem_cons_of_mem _ uye) with listede | adim
            · exact Or.inl (List.mem_append_left _ listede)
            · exact Or.inr adim)
        refine ⟨(islem, birinci, ikinci) :: program, son, by simp; omega, ?_, ?_,
          fun x uye => kapsam x (List.mem_append_left _ uye)⟩
        · unfold degerProgramiKos
          rw [if_pos ⟨cekirdekUye _ birUye, cekirdekUye _ ikiUye⟩]
          simp only [hesap]
          exact kosu
        · intro h uye
          rcases List.mem_cons.mp uye with ayni | geri
          · rw [ayni]
            exact kapsam _ (by simp)
          · exact uyeler h geri

theorem ortak_cekirdek_kopru_ulasilir (sinir : Nat) (baslangic hedef cekirdek : List Nat)
    (kopru : OrtakCekirdekKopru sinir baslangic hedef cekirdek) (kurulumAdimi : Nat)
    (kurulum : List (Islem × Nat × Nat)) (kurulumSon : List Nat)
    (kurulumUzunlugu : kurulum.length ≤ kurulumAdimi)
    (kurulumKosusu : degerProgramiKos sinir kurulum baslangic = some kurulumSon)
    (cekirdekTamam : hedefTamam cekirdek kurulumSon = true) :
    Ulasilir sinir hedef (kurulumAdimi + hedef.length) baslangic := by
  have cekirdekUye : ∀ x, x ∈ cekirdek → x ∈ kurulumSon := (hedefTamam_iff _ _).mp cekirdekTamam
  obtain ⟨program, son, uzunluk, kosu, uyeler, _⟩ := tek_adimda_hedefler sinir cekirdek hedef kurulumSon cekirdekUye
    (by
      intro istenen uye
      rcases kopru.2 istenen uye with baslangicta | adim
      · exact Or.inl (program_listeyi_korur sinir kurulum baslangic kurulumSon kurulumKosusu istenen baslangicta)
      · exact Or.inr adim)
  refine (ulasilir_program_esdegeri _ _ _ _).mpr ⟨kurulum ++ program, son, by simp; omega, ?_, ?_⟩
  · rw [program_birlesimi, kurulumKosusu]
    exact kosu
  · rw [hedefTamam_iff]
    exact uyeler

structure UretimAginiTarifi where
  baslangicSayisi : Nat
  uretimSayisi : Nat
  islem : Nat → Islem
  birinciAta : Nat → Nat
  ikinciAta : Nat → Nat

def UretimAginiTarifi.dugumSayisi (ag : UretimAginiTarifi) : Nat := ag.baslangicSayisi + ag.uretimSayisi

def AgGecerli (sinir : Nat) (ag : UretimAginiTarifi) (deger : Nat → Nat) : Prop :=
  ∀ dugum, ag.baslangicSayisi ≤ dugum → dugum < ag.dugumSayisi →
    ag.birinciAta dugum < dugum ∧ ag.ikinciAta dugum < dugum ∧
    KaideUc sinir (ag.islem dugum) (deger (ag.birinciAta dugum)) (deger (ag.ikinciAta dugum)) (deger dugum)

def HedefKapsar (ag : UretimAginiTarifi) (deger : Nat → Nat) (hedef : List Nat) : Prop :=
  ∀ istenen, istenen ∈ hedef → ∃ dugum, dugum < ag.dugumSayisi ∧ deger dugum = istenen

def BaslangicDegerleri (ag : UretimAginiTarifi) (deger : Nat → Nat) (baslangic : List Nat) : Prop :=
  ag.baslangicSayisi = baslangic.length ∧ ∀ sira, sira < baslangic.length → deger sira = baslangic.getD sira 0

theorem ag_ulasilirligi (sinir : Nat) (ag : UretimAginiTarifi) (deger : Nat → Nat) (hedef baslangic : List Nat)
    (gecerli : AgGecerli sinir ag deger) (kapsam : HedefKapsar ag deger hedef)
    (ilk : BaslangicDegerleri ag deger baslangic) :
    Ulasilir sinir hedef ag.uretimSayisi baslangic := by
  have genel : ∀ kalan oncekiSayisi, oncekiSayisi + kalan = ag.uretimSayisi →
      Ulasilir sinir hedef kalan ((List.range (ag.baslangicSayisi + oncekiSayisi)).map deger) := by
    intro kalan
    induction kalan with
    | zero =>
        intro oncekiSayisi esit
        refine Ulasilir.tamam _ _ ?_
        intro istenen uye
        obtain ⟨dugum, kisa, deg⟩ := kapsam istenen uye
        rw [List.mem_map]
        exact ⟨dugum, by simp only [List.mem_range]; unfold UretimAginiTarifi.dugumSayisi at kisa; omega, deg⟩
    | succ onceki ilerle =>
        intro oncekiSayisi esit
        have dugumKisa : ag.baslangicSayisi + oncekiSayisi < ag.dugumSayisi := by
          unfold UretimAginiTarifi.dugumSayisi; omega
        obtain ⟨birinciKucuk, ikinciKucuk, kaide⟩ := gecerli (ag.baslangicSayisi + oncekiSayisi) (by omega) dugumKisa
        have hesap := (islemSonucu_kaide_uc sinir _ _ _ _).mpr kaide
        refine Ulasilir.adim _ _ (ag.islem (ag.baslangicSayisi + oncekiSayisi))
          (deger (ag.birinciAta (ag.baslangicSayisi + oncekiSayisi)))
          (deger (ag.ikinciAta (ag.baslangicSayisi + oncekiSayisi)))
          (deger (ag.baslangicSayisi + oncekiSayisi)) ?_ ?_ hesap ?_
        · exact List.mem_map.mpr ⟨_, by simp only [List.mem_range]; exact birinciKucuk, rfl⟩
        · exact List.mem_map.mpr ⟨_, by simp only [List.mem_range]; exact ikinciKucuk, rfl⟩
        · have yeni := ilerle (oncekiSayisi + 1) (by omega)
          have esitListe : (List.range (ag.baslangicSayisi + oncekiSayisi)).map deger ++ [deger (ag.baslangicSayisi + oncekiSayisi)]
              = (List.range (ag.baslangicSayisi + (oncekiSayisi + 1))).map deger := by
            rw [← Nat.add_assoc, List.range_succ, List.map_append]
            rfl
          rw [esitListe]
          exact yeni
  have bas := genel ag.uretimSayisi 0 (by omega)
  have listeEsit : (List.range (ag.baslangicSayisi + 0)).map deger = baslangic := by
    apply List.ext_getElem
    · simp [ilk.1]
    · intro sira kisa1 kisa2
      simp only [List.getElem_map, List.getElem_range]
      have deg := ilk.2 sira (by simpa [ilk.1] using kisa1)
      rw [deg]
      simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem (by simpa [ilk.1] using kisa1)]
  rw [listeEsit] at bas
  exact bas

def KatmanKaidesi (ag : UretimAginiTarifi) (katman : Nat → Nat) : Prop :=
  (∀ dugum, dugum < ag.baslangicSayisi → katman dugum = 0) ∧
  ∀ dugum, ag.baslangicSayisi ≤ dugum → dugum < ag.dugumSayisi →
    katman dugum = Nat.max (katman (ag.birinciAta dugum)) (katman (ag.ikinciAta dugum))
      + (if sicramaMi (ag.islem dugum) then 1 else 0)

def DogrusalDerinlikKaidesi (ag : UretimAginiTarifi) (derinlik : Nat → Nat) : Prop :=
  (∀ dugum, dugum < ag.baslangicSayisi → derinlik dugum = 0) ∧
  ∀ dugum, ag.baslangicSayisi ≤ dugum → dugum < ag.dugumSayisi →
    derinlik dugum = if sicramaMi (ag.islem dugum) then 0
      else Nat.max (derinlik (ag.birinciAta dugum)) (derinlik (ag.ikinciAta dugum)) + 1

def UretecMi (ag : UretimAginiTarifi) (katman : Nat → Nat) (kat dugum : Nat) : Prop :=
  dugum < ag.dugumSayisi ∧ katman dugum ≤ kat ∧ (dugum < ag.baslangicSayisi ∨ sicramaMi (ag.islem dugum) = true)

def satirAgirligi (satir : List Terim) : Nat := (satir.map (fun terim => terim.2.natAbs)).sum

def satirEksisi (satir : List Terim) : List Terim := satir.map (fun terim => (terim.1, -terim.2))

theorem satir_degeri_ekle (deger : Nat → Int) (ilk son : List Terim) :
    satirDegeri deger (ilk ++ son) = satirDegeri deger ilk + satirDegeri deger son := by
  unfold satirDegeri
  rw [List.map_append, List.sum_append]

theorem satir_degeri_eksi (deger : Nat → Int) (satir : List Terim) :
    satirDegeri deger (satirEksisi satir) = -satirDegeri deger satir := by
  induction satir with
  | nil => simp [satirEksisi, satirDegeri]
  | cons bas kalan ilerle =>
      unfold satirEksisi at ilerle ⊢
      unfold satirDegeri at ilerle ⊢
      simp only [List.map_cons, List.sum_cons] at ilerle ⊢
      rw [ilerle]
      rw [Int.neg_mul, Int.neg_add]

theorem satir_agirligi_ekle (ilk son : List Terim) :
    satirAgirligi (ilk ++ son) = satirAgirligi ilk + satirAgirligi son := by
  unfold satirAgirligi
  rw [List.map_append, List.sum_append]

theorem satir_agirligi_eksi (satir : List Terim) : satirAgirligi (satirEksisi satir) = satirAgirligi satir := by
  induction satir with
  | nil => simp [satirEksisi, satirAgirligi]
  | cons bas kalan ilerle =>
      unfold satirEksisi at ilerle ⊢
      unfold satirAgirligi at ilerle ⊢
      simp only [List.map_cons, List.sum_cons, Int.natAbs_neg] at ilerle ⊢
      rw [ilerle]

theorem dogrusal_islem_ikisinden_biri (islem : Islem) (dogrusal : ¬ sicramaMi islem = true) :
    islem = Islem.topla ∨ islem = Islem.cikar := by
  cases islem <;> simp [sicramaMi] at dogrusal ⊢

theorem katman_ici_dogrusallik (sinir : Nat) (ag : UretimAginiTarifi) (deger katman derinlik : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (katmanKaidesi : KatmanKaidesi ag katman)
    (derinlikKaidesi : DogrusalDerinlikKaidesi ag derinlik) :
    ∀ dugum, dugum < ag.dugumSayisi → ∃ satir : List Terim,
      (∀ terim, terim ∈ satir → UretecMi ag katman (katman dugum) terim.1) ∧
      (deger dugum : Int) = satirDegeri (fun sira => (deger sira : Int)) satir ∧
      satirAgirligi satir ≤ 2 ^ derinlik dugum := by
  intro dugum
  induction dugum using Nat.strongRecOn with
  | _ dugum ilerle =>
      intro kisa
      by_cases temel : dugum < ag.baslangicSayisi
      · refine ⟨[(dugum, 1)], ?_, ?_, ?_⟩
        · intro terim uye
          simp only [List.mem_singleton] at uye
          subst uye
          exact ⟨kisa, Nat.le_refl _, Or.inl temel⟩
        · simp [satirDegeri]
        · simp [satirAgirligi, derinlikKaidesi.1 dugum temel]
      · have uretimde : ag.baslangicSayisi ≤ dugum := by omega
        by_cases sicrama : sicramaMi (ag.islem dugum) = true
        · refine ⟨[(dugum, 1)], ?_, ?_, ?_⟩
          · intro terim uye
            simp only [List.mem_singleton] at uye
            subst uye
            exact ⟨kisa, Nat.le_refl _, Or.inr sicrama⟩
          · simp [satirDegeri]
          · have sifir := derinlikKaidesi.2 dugum uretimde kisa
            rw [if_pos sicrama] at sifir
            simp [satirAgirligi, sifir]
        · obtain ⟨birinciKucuk, ikinciKucuk, kaideUc⟩ := gecerli dugum uretimde kisa
          have katmanEsit := katmanKaidesi.2 dugum uretimde kisa
          rw [if_neg sicrama] at katmanEsit
          have derinlikEsit := derinlikKaidesi.2 dugum uretimde kisa
          rw [if_neg sicrama] at derinlikEsit
          obtain ⟨birinciSatir, birinciUretec, birinciDeger, birinciAgirlik⟩ :=
            ilerle _ birinciKucuk (by omega)
          obtain ⟨ikinciSatir, ikinciUretec, ikinciDeger, ikinciAgirlik⟩ :=
            ilerle _ ikinciKucuk (by omega)
          have birinciKatman : katman (ag.birinciAta dugum) ≤ katman dugum := by
            rw [katmanEsit]; exact Nat.le_trans (Nat.le_max_left _ _) (Nat.le_add_right _ _)
          have ikinciKatman : katman (ag.ikinciAta dugum) ≤ katman dugum := by
            rw [katmanEsit]; exact Nat.le_trans (Nat.le_max_right _ _) (Nat.le_add_right _ _)
          have birinciYukselt : ∀ terim, terim ∈ birinciSatir → UretecMi ag katman (katman dugum) terim.1 :=
            fun terim uye => by
              obtain ⟨a, b, c⟩ := birinciUretec terim uye
              exact ⟨a, Nat.le_trans b birinciKatman, c⟩
          have ikinciYukselt : ∀ terim, terim ∈ ikinciSatir → UretecMi ag katman (katman dugum) terim.1 :=
            fun terim uye => by
              obtain ⟨a, b, c⟩ := ikinciUretec terim uye
              exact ⟨a, Nat.le_trans b ikinciKatman, c⟩
          have birinciUs : 2 ^ derinlik (ag.birinciAta dugum) ≤ 2 ^ Nat.max (derinlik (ag.birinciAta dugum)) (derinlik (ag.ikinciAta dugum)) :=
            Nat.pow_le_pow_right (by omega) (Nat.le_max_left _ _)
          have ikinciUs : 2 ^ derinlik (ag.ikinciAta dugum) ≤ 2 ^ Nat.max (derinlik (ag.birinciAta dugum)) (derinlik (ag.ikinciAta dugum)) :=
            Nat.pow_le_pow_right (by omega) (Nat.le_max_right _ _)
          have ikiKati : 2 ^ (Nat.max (derinlik (ag.birinciAta dugum)) (derinlik (ag.ikinciAta dugum)) + 1)
              = 2 ^ Nat.max (derinlik (ag.birinciAta dugum)) (derinlik (ag.ikinciAta dugum)) * 2 := Nat.pow_succ ..
          rcases dogrusal_islem_ikisinden_biri _ sicrama with topla | cikar
          · rw [topla] at kaideUc
            unfold KaideUc at kaideUc
            obtain ⟨_, _, esit, _⟩ := kaideUc
            refine ⟨birinciSatir ++ ikinciSatir, ?_, ?_, ?_⟩
            · intro terim uye
              rcases List.mem_append.mp uye with sol | sag
              · exact birinciYukselt terim sol
              · exact ikinciYukselt terim sag
            · rw [satir_degeri_ekle, ← birinciDeger, ← ikinciDeger, esit]
              omega
            · rw [satir_agirligi_ekle, derinlikEsit, ikiKati]
              omega
          · rw [cikar] at kaideUc
            unfold KaideUc at kaideUc
            obtain ⟨_, _, esit, kucuk⟩ := kaideUc
            refine ⟨birinciSatir ++ satirEksisi ikinciSatir, ?_, ?_, ?_⟩
            · intro terim uye
              rcases List.mem_append.mp uye with sol | sag
              · exact birinciYukselt terim sol
              · unfold satirEksisi at sag
                obtain ⟨eski, eskiUye, esitTerim⟩ := List.mem_map.mp sag
                rw [← esitTerim]
                exact ikinciYukselt eski eskiUye
            · rw [satir_degeri_ekle, satir_degeri_eksi, ← birinciDeger, ← ikinciDeger, esit]
              omega
            · rw [satir_agirligi_ekle, satir_agirligi_eksi, derinlikEsit, ikiKati]
              omega

theorem carpma_bolme_cebirsel (sinir : Nat) (ag : UretimAginiTarifi) (deger : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (dugum : Nat) (uretimde : ag.baslangicSayisi ≤ dugum)
    (kisa : dugum < ag.dugumSayisi) :
    (ag.islem dugum = Islem.carp → deger dugum = deger (ag.birinciAta dugum) * deger (ag.ikinciAta dugum)) ∧
    (ag.islem dugum = Islem.bol → deger dugum * deger (ag.ikinciAta dugum) = deger (ag.birinciAta dugum)) := by
  obtain ⟨_, _, kaideUc⟩ := gecerli dugum uretimde kisa
  constructor
  · intro carp
    rw [carp] at kaideUc
    exact kaideUc.2.2.1
  · intro bol
    rw [bol] at kaideUc
    exact kaideUc.2.2.1

def KokSayisi (ag : UretimAginiTarifi) (katman : Nat → Nat) (kat : Nat) : Nat :=
  ((List.range ag.uretimSayisi).filter (fun sira =>
    decide (katman (ag.baslangicSayisi + sira) = kat) && sicramaMi (ag.islem (ag.baslangicSayisi + sira)))).length

def DogrusalSayisi (ag : UretimAginiTarifi) (katman : Nat → Nat) (kat : Nat) : Nat :=
  ((List.range ag.uretimSayisi).filter (fun sira =>
    decide (katman (ag.baslangicSayisi + sira) = kat) && !sicramaMi (ag.islem (ag.baslangicSayisi + sira)))).length

theorem filtre_uzunlugu_toplami (liste : List Nat) (ilk son : Nat → Bool) :
    (liste.filter (fun x => ilk x && son x)).length + (liste.filter (fun x => ilk x && !son x)).length
      = (liste.filter ilk).length := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.filter_cons]
      cases h1 : ilk bas <;> cases h2 : son bas <;> simp [h1, h2] <;> omega

theorem kok_ve_dogrusal_katman_toplami (ag : UretimAginiTarifi) (katman : Nat → Nat) (kat : Nat) :
    KokSayisi ag katman kat + DogrusalSayisi ag katman kat
      = ((List.range ag.uretimSayisi).filter (fun sira => decide (katman (ag.baslangicSayisi + sira) = kat))).length :=
  filtre_uzunlugu_toplami _ _ _

theorem sifir_toplami (liste : List Nat) (f : Nat → Nat) (hepsi : ∀ x, x ∈ liste → f x = 0) :
    (liste.map f).sum = 0 := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rw [hepsi bas (List.mem_cons_self ..), ilerle (fun x uye => hepsi x (List.mem_cons_of_mem _ uye))]

theorem toplam_ekle (liste : List Nat) (f g : Nat → Nat) :
    (liste.map (fun x => f x + g x)).sum = (liste.map f).sum + (liste.map g).sum := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rw [ilerle]
      omega

theorem filtre_katman_toplami (liste : List Nat) (katman : Nat → Nat) (tavan : Nat)
    (sinirli : ∀ x, x ∈ liste → katman x ≤ tavan) :
    ((List.range (tavan + 1)).map (fun kat => (liste.filter (fun x => decide (katman x = kat))).length)).sum
      = liste.length := by
  induction liste with
  | nil =>
      apply sifir_toplami
      intro kat _
      simp
  | cons bas kalan ilerle =>
      have kalanSinirli : ∀ x, x ∈ kalan → katman x ≤ tavan := fun x uye => sinirli x (List.mem_cons_of_mem _ uye)
      have ilerleSonuc := ilerle kalanSinirli
      have basSinirli := sinirli bas (List.mem_cons_self ..)
      have bolme : ∀ kat, (List.filter (fun x => decide (katman x = kat)) (bas :: kalan)).length
          = (if katman bas = kat then 1 else 0) + (kalan.filter (fun x => decide (katman x = kat))).length := by
        intro kat
        simp only [List.filter_cons]
        by_cases e : katman bas = kat
        · simp [e]; omega
        · simp [e]
      simp only [bolme]
      rw [toplam_ekle]
      rw [ilerleSonuc]
      have bir : ((List.range (tavan + 1)).map (fun kat => if katman bas = kat then 1 else 0)).sum = 1 := by
        clear ilerle ilerleSonuc bolme sinirli kalanSinirli
        generalize katman bas = a at basSinirli ⊢
        induction tavan with
        | zero => simp at basSinirli; subst basSinirli; simp
        | succ n tumevarim =>
            rw [List.range_succ, List.map_append, List.sum_append]
            rcases Nat.lt_or_ge a (n + 1) with kucuk | buyuk
            · have := tumevarim (by omega)
              simp [this]
              omega
            · have esit : a = n + 1 := by omega
              subst esit
              have sifir : ((List.range (n + 1)).map (fun kat => if n + 1 = kat then 1 else 0)).sum = 0 := by
                apply sifir_toplami
                intro kat katUye
                have : kat < n + 1 := List.mem_range.mp katUye
                simp; omega
              rw [sifir]; simp
      rw [bir]
      simp
      omega

theorem uretim_sayisi_katman_toplami (ag : UretimAginiTarifi) (katman : Nat → Nat) (tavan : Nat)
    (sinirli : ∀ sira, sira < ag.uretimSayisi → katman (ag.baslangicSayisi + sira) ≤ tavan) :
    ((List.range (tavan + 1)).map (fun kat => KokSayisi ag katman kat + DogrusalSayisi ag katman kat)).sum
      = ag.uretimSayisi := by
  have esit : (List.range (tavan + 1)).map (fun kat => KokSayisi ag katman kat + DogrusalSayisi ag katman kat)
      = (List.range (tavan + 1)).map (fun kat => (((List.range ag.uretimSayisi).filter
          (fun sira => decide (katman (ag.baslangicSayisi + sira) = kat))).length)) :=
    List.map_congr_left (fun kat _ => kok_ve_dogrusal_katman_toplami ag katman kat)
  rw [esit]
  have := filtre_katman_toplami (List.range ag.uretimSayisi) (fun sira => katman (ag.baslangicSayisi + sira)) tavan
    (fun x uye => sinirli x (List.mem_range.mp uye))
  rw [this]
  simp

theorem satir_degeri_bolunur (deger : Nat → Int) (bolen : Int) (satir : List Terim)
    (hepsi : ∀ terim, terim ∈ satir → bolen ∣ deger terim.1) : bolen ∣ satirDegeri deger satir := by
  induction satir with
  | nil => exact ⟨0, by simp [satirDegeri]⟩
  | cons bas kalan ilerle =>
      unfold satirDegeri at ilerle ⊢
      simp only [List.map_cons, List.sum_cons]
      have birinci : bolen ∣ bas.2 * deger bas.1 := by
        obtain ⟨k, hk⟩ := hepsi bas (List.mem_cons_self ..)
        exact ⟨bas.2 * k, by rw [hk, Int.mul_left_comm]⟩
      have ikinci := ilerle (fun terim uye => hepsi terim (List.mem_cons_of_mem _ uye))
      exact Int.dvd_add birinci ikinci

theorem uretec_katman_buyur (ag : UretimAginiTarifi) (katman : Nat → Nat) (kucuk buyuk dugum : Nat)
    (kisa : kucuk ≤ buyuk) (uretec : UretecMi ag katman kucuk dugum) : UretecMi ag katman buyuk dugum :=
  ⟨uretec.1, Nat.le_trans uretec.2.1 kisa, uretec.2.2⟩

theorem ortak_bolen_katmani_boler (sinir : Nat) (ag : UretimAginiTarifi) (deger katman derinlik : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (katmanKaidesi : KatmanKaidesi ag katman)
    (derinlikKaidesi : DogrusalDerinlikKaidesi ag derinlik) (bolen kat : Nat)
    (ureteclerBolunur : ∀ uretec, UretecMi ag katman kat uretec → bolen ∣ deger uretec)
    (dugum : Nat) (kisa : dugum < ag.dugumSayisi) (katmanda : katman dugum ≤ kat) :
    bolen ∣ deger dugum := by
  obtain ⟨satir, uretec, esit, _⟩ := katman_ici_dogrusallik sinir ag deger katman derinlik gecerli katmanKaidesi derinlikKaidesi dugum kisa
  have tamsayi : (bolen : Int) ∣ (deger dugum : Int) := by
    rw [esit]
    apply satir_degeri_bolunur
    intro terim uye
    exact Int.natCast_dvd_natCast.mpr (ureteclerBolunur terim.1 (uretec_katman_buyur ag katman _ kat _ katmanda (uretec terim uye)))
  exact Int.natCast_dvd_natCast.mp tamsayi

theorem carpim_koku_ortak_bolen_korur (sinir : Nat) (ag : UretimAginiTarifi) (deger katman derinlik : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (katmanKaidesi : KatmanKaidesi ag katman)
    (derinlikKaidesi : DogrusalDerinlikKaidesi ag derinlik) (bolen kat : Nat)
    (ureteclerBolunur : ∀ uretec, UretecMi ag katman kat uretec → bolen ∣ deger uretec)
    (dugum : Nat) (uretimde : ag.baslangicSayisi ≤ dugum) (kisa : dugum < ag.dugumSayisi)
    (carpimdir : ag.islem dugum = Islem.carp) (katmani : katman dugum = kat + 1) :
    bolen ∣ deger dugum := by
  obtain ⟨birinciKucuk, ikinciKucuk, _⟩ := gecerli dugum uretimde kisa
  have katmanEsit := katmanKaidesi.2 dugum uretimde kisa
  have sicrama : sicramaMi (ag.islem dugum) = true := by rw [carpimdir]; rfl
  rw [if_pos sicrama] at katmanEsit
  have birinciKat : katman (ag.birinciAta dugum) ≤ kat := by
    have maksimum : Nat.max (katman (ag.birinciAta dugum)) (katman (ag.ikinciAta dugum)) = kat :=
      Nat.add_right_cancel (katmanEsit.symm.trans katmani)
    rw [← maksimum]
    exact Nat.le_max_left _ _
  have birinciBolunur := ortak_bolen_katmani_boler sinir ag deger katman derinlik gecerli katmanKaidesi derinlikKaidesi
    bolen kat ureteclerBolunur (ag.birinciAta dugum) (by omega) birinciKat
  obtain ⟨_, _, kaideUc⟩ := gecerli dugum uretimde kisa
  rw [carpimdir] at kaideUc
  have esit := kaideUc.2.2.1
  rw [esit]
  exact Nat.dvd_mul_right_of_dvd birinciBolunur _

theorem yeni_bolen_zorunlulugu (sinir : Nat) (ag : UretimAginiTarifi) (deger katman derinlik : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (katmanKaidesi : KatmanKaidesi ag katman)
    (derinlikKaidesi : DogrusalDerinlikKaidesi ag derinlik) (bolen : Nat)
    (dugum : Nat) (kisa : dugum < ag.dugumSayisi) (bolunmez : ¬ bolen ∣ deger dugum) :
    ∃ uretec, UretecMi ag katman (katman dugum) uretec ∧ ¬ bolen ∣ deger uretec := by
  refine Classical.byContradiction (fun hepsiBolunur => ?_)
  apply bolunmez
  apply ortak_bolen_katmani_boler sinir ag deger katman derinlik gecerli katmanKaidesi derinlikKaidesi bolen (katman dugum) _ dugum kisa (Nat.le_refl _)
  intro uretec uye
  exact Classical.byContradiction (fun bolunmeyen => hepsiBolunur ⟨uretec, uye, bolunmeyen⟩)

theorem satir_degeri_mutlak_sinir (deger : Nat → Int) (tavan : Nat) (satir : List Terim)
    (sinirli : ∀ terim, terim ∈ satir → (deger terim.1).natAbs ≤ tavan) :
    (satirDegeri deger satir).natAbs ≤ satirAgirligi satir * tavan := by
  induction satir with
  | nil => simp [satirDegeri, satirAgirligi]
  | cons bas kalan ilerle =>
      have kalanSonuc := ilerle (fun terim uye => sinirli terim (List.mem_cons_of_mem _ uye))
      have basSonuc := sinirli bas (List.mem_cons_self ..)
      unfold satirDegeri at kalanSonuc ⊢
      unfold satirAgirligi at kalanSonuc ⊢
      simp only [List.map_cons, List.sum_cons] at kalanSonuc ⊢
      have ucgen := Int.natAbs_add_le (bas.2 * deger bas.1) (List.map (fun terim => terim.2 * deger terim.1) kalan).sum
      rw [Int.natAbs_mul] at ucgen
      have carp : bas.2.natAbs * (deger bas.1).natAbs ≤ bas.2.natAbs * tavan := Nat.mul_le_mul_left _ basSonuc
      rw [Nat.add_mul]
      omega

theorem tavan_siniri (sinir : Nat) (ag : UretimAginiTarifi) (deger katman derinlik : Nat → Nat)
    (gecerli : AgGecerli sinir ag deger) (katmanKaidesi : KatmanKaidesi ag katman)
    (derinlikKaidesi : DogrusalDerinlikKaidesi ag derinlik) (tavan : Nat)
    (ureteclerSinirli : ∀ uretec, uretec < ag.dugumSayisi → deger uretec ≤ tavan)
    (dugum : Nat) (kisa : dugum < ag.dugumSayisi) :
    deger dugum ≤ 2 ^ derinlik dugum * tavan := by
  obtain ⟨satir, uretec, esit, agirlik⟩ := katman_ici_dogrusallik sinir ag deger katman derinlik gecerli katmanKaidesi derinlikKaidesi dugum kisa
  have mutlak := satir_degeri_mutlak_sinir (fun sira => (deger sira : Int)) tavan satir
    (fun terim uye => by
      have := ureteclerSinirli terim.1 (uretec terim uye).1
      simpa using this)
  rw [← esit] at mutlak
  simp only [Int.natAbs_natCast] at mutlak
  exact Nat.le_trans mutlak (Nat.mul_le_mul_right _ agirlik)

def SonradanKullanilir (ag : UretimAginiTarifi) (son dugum : Nat) : Bool :=
  (List.range ag.uretimSayisi).any (fun komut =>
    decide (son ≤ komut) &&
      (decide (ag.birinciAta (ag.baslangicSayisi + komut) = dugum) ||
        decide (ag.ikinciAta (ag.baslangicSayisi + komut) = dugum)))

def YukluDugumler (ag : UretimAginiTarifi) (dogum son : Nat) : List Nat :=
  (List.range dogum).filter (fun dugum => SonradanKullanilir ag son dugum)

def GenislikSarti (ag : UretimAginiTarifi) : Prop :=
  ag.baslangicSayisi ≤ 48 ∧
    ∀ komut, komut < ag.uretimSayisi → (YukluDugumler ag (ag.baslangicSayisi + komut) (komut + 1)).length < 48

theorem sonradan_kullanilir_iff (ag : UretimAginiTarifi) (son dugum : Nat) :
    SonradanKullanilir ag son dugum = true ↔
      ∃ komut, komut < ag.uretimSayisi ∧ son ≤ komut ∧
        (ag.birinciAta (ag.baslangicSayisi + komut) = dugum ∨ ag.ikinciAta (ag.baslangicSayisi + komut) = dugum) := by
  unfold SonradanKullanilir
  rw [List.any_eq_true]
  constructor
  · rintro ⟨komut, uye, sart⟩
    simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq] at sart
    exact ⟨komut, List.mem_range.mp uye, sart.1, sart.2⟩
  · rintro ⟨komut, kisa, sonSart, ata⟩
    refine ⟨komut, List.mem_range.mpr kisa, ?_⟩
    simp only [Bool.and_eq_true, Bool.or_eq_true, decide_eq_true_eq]
    exact ⟨sonSart, ata⟩

theorem yuklu_dugum_iff (ag : UretimAginiTarifi) (dogum son dugum : Nat) :
    dugum ∈ YukluDugumler ag dogum son ↔ dugum < dogum ∧ SonradanKullanilir ag son dugum = true := by
  unfold YukluDugumler
  rw [List.mem_filter, List.mem_range]

theorem sonradan_kullanilir_erken (ag : UretimAginiTarifi) (erken geç dugum : Nat) (sira : erken ≤ geç)
    (kullanilir : SonradanKullanilir ag geç dugum = true) : SonradanKullanilir ag erken dugum = true := by
  obtain ⟨komut, kisa, sonSart, ata⟩ := (sonradan_kullanilir_iff ag geç dugum).mp kullanilir
  exact (sonradan_kullanilir_iff ag erken dugum).mpr ⟨komut, kisa, Nat.le_trans sira sonSart, ata⟩

theorem program_calistir_ekle (sinir : Nat) (komut : Komut) :
    ∀ (komutlar : List Komut) (durum : Durum) (sonuclar : List Nat),
      programCalistir sinir (komutlar ++ [komut]) durum sonuclar =
        match programCalistir sinir komutlar durum sonuclar with
        | some (yeni, birikmis) => programCalistir sinir [komut] yeni birikmis
        | none => none := by
  intro komutlar
  induction komutlar with
  | nil => intro d s; simp [programCalistir]
  | cons bas kalan ilerle =>
      intro d s
      simp only [List.cons_append, programCalistir]
      cases h : komutUygula sinir d bas with
      | none => simp
      | some par =>
          obtain ⟨yeni, sonuc⟩ := par
          simp only []
          exact ilerle yeni (s ++ [sonuc])

theorem bos_oda_bulunur (yuklu : List Oda) (sigar : yuklu.length < 48) : ∃ oda : Oda, oda ∉ yuklu := by
  refine Classical.byContradiction (fun yok => ?_)
  have hepsi : List.finRange 48 ⊆ yuklu := by
    intro oda _
    exact Classical.byContradiction (fun degil => yok ⟨oda, degil⟩)
  have := List.Nodup.length_le_of_subset (List.nodup_finRange 48) hepsi
  rw [List.length_finRange] at this
  omega

def OdaYerlesimi (ag : UretimAginiTarifi) (deger : Nat → Nat) (durum : Durum) (yer : Nat → Oda)
    (dogum son : Nat) : Prop :=
  (∀ dugum, dugum ∈ YukluDugumler ag dogum son → durum (yer dugum) = some (deger dugum)) ∧
  (∀ dugum diger, dugum ∈ YukluDugumler ag dogum son → diger ∈ YukluDugumler ag dogum son →
    yer dugum = yer diger → dugum = diger)

theorem genel_oda_tertibi (vazife : Vazife) (ag : UretimAginiTarifi) (deger : Nat → Nat)
    (gecerli : AgGecerli vazife.sinir ag deger) (ilk : BaslangicDegerleri ag deger vazife.baslangic)
    (genislik : GenislikSarti ag) :
    ∀ adim, adim ≤ ag.uretimSayisi → ∃ (komutlar : List Komut) (durum : Durum) (yer : Nat → Oda),
      komutlar.length = adim ∧
      programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] =
        some (durum, (List.range adim).map (fun komut => deger (ag.baslangicSayisi + komut))) ∧
      OdaYerlesimi ag deger durum yer (ag.baslangicSayisi + adim) adim := by
  intro adim
  induction adim with
  | zero =>
      intro _
      refine ⟨[], durumBaslangic vazife, fun dugum => if oda : dugum < 48 then ⟨dugum, oda⟩ else ⟨0, by decide⟩,
        rfl, by simp [programCalistir], ?_, ?_⟩
      · intro dugum uye
        obtain ⟨kucuk, _⟩ := (yuklu_dugum_iff _ _ _ _).mp uye
        have kucukBaslangic : dugum < vazife.baslangic.length := by
          have := ilk.1; omega
        have kucuk48 : dugum < 48 := by
          have := genislik.1; have := ilk.1; omega
        simp only [kucuk48, dif_pos]
        unfold durumBaslangic
        rw [ilk.2 dugum kucukBaslangic, List.getElem?_eq_getElem kucukBaslangic]
        simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem kucukBaslangic]
      · intro dugum diger uyeBir uyeIki esit
        obtain ⟨kucukBir, _⟩ := (yuklu_dugum_iff _ _ _ _).mp uyeBir
        obtain ⟨kucukIki, _⟩ := (yuklu_dugum_iff _ _ _ _).mp uyeIki
        have s48 := genislik.1
        have bir48 : dugum < 48 := by omega
        have iki48 : diger < 48 := by omega
        simp only [bir48, iki48, dif_pos] at esit
        exact congrArg Fin.val esit
  | succ adim ilerle =>
      intro kisa
      obtain ⟨komutlar, durum, yer, uzunluk, kosu, yerlesim⟩ := ilerle (by omega)
      have yeni := adim
      -- yeni düğüm numarası
      have dugumKisa : ag.baslangicSayisi + adim < ag.dugumSayisi := by
        unfold UretimAginiTarifi.dugumSayisi; omega
      have uretimde : ag.baslangicSayisi ≤ ag.baslangicSayisi + adim := Nat.le_add_right _ _
      obtain ⟨birinciKucuk, ikinciKucuk, kaideUc⟩ := gecerli _ uretimde dugumKisa
      have islemEsit := (islemSonucu_kaide_uc vazife.sinir (ag.islem (ag.baslangicSayisi + adim))
        (deger (ag.birinciAta (ag.baslangicSayisi + adim))) (deger (ag.ikinciAta (ag.baslangicSayisi + adim)))
        (deger (ag.baslangicSayisi + adim))).mpr kaideUc
      have birinciYuklu : ag.birinciAta (ag.baslangicSayisi + adim) ∈ YukluDugumler ag (ag.baslangicSayisi + adim) adim :=
        (yuklu_dugum_iff _ _ _ _).mpr ⟨birinciKucuk, (sonradan_kullanilir_iff _ _ _).mpr
          ⟨adim, by omega, Nat.le_refl _, Or.inl rfl⟩⟩
      have ikinciYuklu : ag.ikinciAta (ag.baslangicSayisi + adim) ∈ YukluDugumler ag (ag.baslangicSayisi + adim) adim :=
        (yuklu_dugum_iff _ _ _ _).mpr ⟨ikinciKucuk, (sonradan_kullanilir_iff _ _ _).mpr
          ⟨adim, by omega, Nat.le_refl _, Or.inr rfl⟩⟩
      obtain ⟨bos, bosDegil⟩ := bos_oda_bulunur
        ((YukluDugumler ag (ag.baslangicSayisi + adim) (adim + 1)).map yer)
        (by rw [List.length_map]; exact genislik.2 adim (by omega))
      let komut : Komut := ⟨ag.islem (ag.baslangicSayisi + adim), yer (ag.birinciAta (ag.baslangicSayisi + adim)), yer (ag.ikinciAta (ag.baslangicSayisi + adim)), bos⟩
      have uygula : komutUygula vazife.sinir durum komut =
          some (durumYaz durum bos (deger (ag.baslangicSayisi + adim)), deger (ag.baslangicSayisi + adim)) := by
        unfold komutUygula
        simp only [komut]
        rw [yerlesim.1 _ birinciYuklu, yerlesim.1 _ ikinciYuklu]
        simp only []
        rw [islemEsit]
      refine ⟨komutlar ++ [komut], durumYaz durum bos (deger (ag.baslangicSayisi + adim)),
        fun dugum => if dugum = ag.baslangicSayisi + adim then bos else yer dugum, ?_, ?_, ?_, ?_⟩
      · simp [uzunluk]
      · rw [program_calistir_ekle, kosu]
        simp only [programCalistir, uygula, List.range_succ, List.map_append]
        simp
      · intro dugum uye
        obtain ⟨kucuk, kullanilir⟩ := (yuklu_dugum_iff _ _ _ _).mp uye
        by_cases yeniMi : dugum = ag.baslangicSayisi + adim
        · subst yeniMi
          simp [durumYaz]
        · have eskiKucuk : dugum < ag.baslangicSayisi + adim := by omega
          have eskiYuklu : dugum ∈ YukluDugumler ag (ag.baslangicSayisi + adim) (adim + 1) :=
            (yuklu_dugum_iff _ _ _ _).mpr ⟨eskiKucuk, kullanilir⟩
          have eskiYukluEvvel : dugum ∈ YukluDugumler ag (ag.baslangicSayisi + adim) adim :=
            (yuklu_dugum_iff _ _ _ _).mpr ⟨eskiKucuk, sonradan_kullanilir_erken _ _ _ _ (Nat.le_succ _) kullanilir⟩
          have farkli : yer dugum ≠ bos := fun esit =>
            bosDegil (List.mem_map.mpr ⟨dugum, eskiYuklu, esit⟩)
          simp only [yeniMi, if_false]
          unfold durumYaz
          rw [if_neg farkli]
          exact yerlesim.1 dugum eskiYukluEvvel
      · intro dugum diger uyeBir uyeIki esit
        obtain ⟨kucukBir, kullanilirBir⟩ := (yuklu_dugum_iff _ _ _ _).mp uyeBir
        obtain ⟨kucukIki, kullanilirIki⟩ := (yuklu_dugum_iff _ _ _ _).mp uyeIki
        have farkliOda : ∀ k, k < ag.baslangicSayisi + adim → SonradanKullanilir ag (adim + 1) k = true →
            yer k ≠ bos := by
          intro k kKucuk kKullanilir esitOda
          exact bosDegil (List.mem_map.mpr ⟨k, (yuklu_dugum_iff _ _ _ _).mpr ⟨kKucuk, kKullanilir⟩, esitOda⟩)
        have evvel : ∀ k, k < ag.baslangicSayisi + adim → SonradanKullanilir ag (adim + 1) k = true →
            k ∈ YukluDugumler ag (ag.baslangicSayisi + adim) adim := fun k kKucuk kKullanilir =>
          (yuklu_dugum_iff _ _ _ _).mpr ⟨kKucuk, sonradan_kullanilir_erken _ _ _ _ (Nat.le_succ _) kKullanilir⟩
        by_cases birYeni : dugum = ag.baslangicSayisi + adim
        · by_cases ikiYeni : diger = ag.baslangicSayisi + adim
          · rw [birYeni, ikiYeni]
          · exfalso
            have ikiEski : diger < ag.baslangicSayisi + adim := by omega
            simp only [birYeni, ikiYeni, if_true, if_false] at esit
            exact farkliOda diger ikiEski kullanilirIki esit.symm
        · by_cases ikiYeni : diger = ag.baslangicSayisi + adim
          · exfalso
            have birEski : dugum < ag.baslangicSayisi + adim := by omega
            simp only [birYeni, ikiYeni, if_true, if_false] at esit
            exact farkliOda dugum birEski kullanilirBir esit
          · have birEski : dugum < ag.baslangicSayisi + adim := by omega
            have ikiEski : diger < ag.baslangicSayisi + adim := by omega
            simp only [birYeni, ikiYeni, if_false] at esit
            exact yerlesim.2 dugum diger (evvel dugum birEski kullanilirBir) (evvel diger ikiEski kullanilirIki) esit

theorem oda_eleme_genel_yeter (vazife : Vazife) (ag : UretimAginiTarifi) (deger : Nat → Nat)
    (vazifeTamam : vazifeGecerli vazife = true)
    (gecerli : AgGecerli vazife.sinir ag deger) (ilk : BaslangicDegerleri ag deger vazife.baslangic)
    (kapsam : HedefKapsar ag deger vazife.hedef) (genislik : GenislikSarti ag)
    (sinirli : ag.uretimSayisi ≤ 4096) :
    ∃ komutlar, komutlar.length = ag.uretimSayisi ∧ gecerliCozum vazife komutlar = true := by
  obtain ⟨komutlar, durum, yer, uzunluk, kosu, _⟩ := genel_oda_tertibi vazife ag deger gecerli ilk genislik
    ag.uretimSayisi (Nat.le_refl _)
  refine ⟨komutlar, uzunluk, kosudan_gecerli vazife komutlar durum _ vazifeTamam (by omega) kosu ?_⟩
  intro istenen uye
  obtain ⟨dugum, kisa, esit⟩ := kapsam istenen uye
  by_cases temel : dugum < ag.baslangicSayisi
  · left
    have kucuk : dugum < vazife.baslangic.length := by have := ilk.1; omega
    have := ilk.2 dugum kucuk
    rw [esit] at this
    rw [this]
    simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem kucuk]
  · right
    apply List.mem_map.mpr
    refine ⟨dugum - ag.baslangicSayisi, List.mem_range.mpr ?_, ?_⟩
    · unfold UretimAginiTarifi.dugumSayisi at kisa; omega
    · have : ag.baslangicSayisi + (dugum - ag.baslangicSayisi) = dugum := by omega
      rw [this]; exact esit

theorem genislik_ilk_adet_ve_sure (ag : UretimAginiTarifi) (sigar : ag.baslangicSayisi + ag.uretimSayisi ≤ 48) :
    GenislikSarti ag := by
  refine ⟨by omega, ?_⟩
  intro komut kisa
  have tavan : (YukluDugumler ag (ag.baslangicSayisi + komut) (komut + 1)).length ≤ ag.baslangicSayisi + komut := by
    unfold YukluDugumler
    have := List.length_filter_le (fun dugum => SonradanKullanilir ag (komut + 1) dugum) (List.range (ag.baslangicSayisi + komut))
    rw [List.length_range] at this
    exact this
  omega

def sahipIzle (ilkSayi : Nat) : List Komut → Nat → (Oda → Option Nat) → (Oda → Option Nat)
  | [], _, sahip => sahip
  | komut :: kalan, sira, sahip =>
      sahipIzle ilkSayi kalan (sira + 1) (fun oda => if oda = komut.yazilan then some (ilkSayi + sira) else sahip oda)

def ilkSahip (ilkSayi : Nat) : Oda → Option Nat := fun oda => if oda.val < ilkSayi then some oda.val else none

def sahipZamani (ilkSayi : Nat) (komutlar : List Komut) (sira : Nat) : Oda → Option Nat :=
  sahipIzle ilkSayi (komutlar.take sira) 0 (ilkSahip ilkSayi)

theorem sahip_izle_ekle (ilkSayi : Nat) (komut : Komut) :
    ∀ (liste : List Komut) (sira : Nat) (sahip : Oda → Option Nat),
      sahipIzle ilkSayi (liste ++ [komut]) sira sahip =
        fun oda => if oda = komut.yazilan then some (ilkSayi + sira + liste.length)
          else sahipIzle ilkSayi liste sira sahip oda := by
  intro liste
  induction liste with
  | nil => intro sira sahip; funext oda; simp [sahipIzle]
  | cons bas kalan ilerle =>
      intro sira sahip
      simp only [List.cons_append, sahipIzle]
      rw [ilerle]
      funext oda
      simp only [List.length_cons]
      have : ilkSayi + (sira + 1) + kalan.length = ilkSayi + sira + (kalan.length + 1) := by omega
      rw [this]

theorem sahip_zamani_adim (ilkSayi : Nat) (komutlar : List Komut) (adim : Nat) (kisa : adim < komutlar.length) :
    sahipZamani ilkSayi komutlar (adim + 1) =
      fun oda => if oda = (komutlar[adim]'kisa).yazilan then some (ilkSayi + adim)
        else sahipZamani ilkSayi komutlar adim oda := by
  unfold sahipZamani
  rw [List.take_add_one, List.getElem?_eq_getElem kisa]
  simp only [Option.toList_some]
  rw [sahip_izle_ekle]
  funext oda
  have uzun : (List.take adim komutlar).length = adim := by
    rw [List.length_take]; omega
  rw [uzun]
  simp

theorem program_calistir_birles (sinir : Nat) :
    ∀ (ilk son : List Komut) (durum : Durum) (sonuclar : List Nat),
      programCalistir sinir (ilk ++ son) durum sonuclar =
        match programCalistir sinir ilk durum sonuclar with
        | some (yeni, birikmis) => programCalistir sinir son yeni birikmis
        | none => none := by
  intro ilk
  induction ilk with
  | nil => intro son d s; simp [programCalistir]
  | cons bas kalan ilerle =>
      intro son d s
      simp only [List.cons_append, programCalistir]
      cases h : komutUygula sinir d bas with
      | none => simp
      | some par =>
          obtain ⟨yeni, sonuc⟩ := par
          simp only []
          exact ilerle son yeni (s ++ [sonuc])

theorem program_calistir_oneki (sinir : Nat) :
    ∀ (komutlar : List Komut) (durum sonDurum : Durum) (sonuclar tum : List Nat),
      programCalistir sinir komutlar durum sonuclar = some (sonDurum, tum) →
        ∃ ek, tum = sonuclar ++ ek ∧ ek.length = komutlar.length := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro d sd s t kosu
      simp only [programCalistir, Option.some.injEq, Prod.mk.injEq] at kosu
      exact ⟨[], by rw [← kosu.2]; simp, rfl⟩
  | cons bas kalan ilerle =>
      intro d sd s t kosu
      simp only [programCalistir] at kosu
      cases h : komutUygula sinir d bas with
      | none => rw [h] at kosu; simp at kosu
      | some par =>
          obtain ⟨yeni, sonuc⟩ := par
          rw [h] at kosu
          simp only [] at kosu
          obtain ⟨ek, esit, uzun⟩ := ilerle yeni sd (s ++ [sonuc]) t kosu
          exact ⟨sonuc :: ek, by rw [esit]; simp, by simp [uzun]⟩

theorem komut_adimi (vazife : Vazife) (komutlar : List Komut) (sonDurum : Durum) (ek : List Nat)
    (kosu : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek))
    (adim : Nat) (kisa : adim < komutlar.length) (durum : Durum) (onek : List Nat)
    (oncekiKosu : programCalistir vazife.sinir (komutlar.take adim) (durumBaslangic vazife) [] = some (durum, onek)) :
    ∃ yeni z ek2, komutUygula vazife.sinir durum (komutlar[adim]'kisa) = some (yeni, z) ∧
      programCalistir vazife.sinir (komutlar.take (adim + 1)) (durumBaslangic vazife) [] = some (yeni, onek ++ [z]) ∧
      ek = onek ++ z :: ek2 := by
  have takeEsit : komutlar.take (adim + 1) = komutlar.take adim ++ [komutlar[adim]'kisa] := by
    rw [List.take_add_one, List.getElem?_eq_getElem kisa]; rfl
  have ayrik := program_calistir_birles vazife.sinir (komutlar.take (adim + 1)) (komutlar.drop (adim + 1))
    (durumBaslangic vazife) []
  rw [List.take_append_drop, kosu] at ayrik
  have birlesik := program_calistir_birles vazife.sinir (komutlar.take adim) [komutlar[adim]'kisa]
    (durumBaslangic vazife) []
  rw [← takeEsit, oncekiKosu] at birlesik
  cases uygula : komutUygula vazife.sinir durum (komutlar[adim]'kisa) with
  | none =>
      simp only [programCalistir, uygula] at birlesik
      rw [birlesik] at ayrik
      simp at ayrik
  | some par =>
      obtain ⟨yeni, z⟩ := par
      simp only [programCalistir, uygula] at birlesik
      rw [birlesik] at ayrik
      simp only [] at ayrik
      obtain ⟨ek2, esit, _⟩ := program_calistir_oneki vazife.sinir _ _ _ _ _ ayrik.symm
      exact ⟨yeni, z, ek2, rfl, birlesik, by rw [esit]; simp⟩

theorem komut_uygula_ayrisimi (sinir : Nat) (durum : Durum) (komut : Komut) (yeni : Durum) (sonuc : Nat)
    (uygula : komutUygula sinir durum komut = some (yeni, sonuc)) :
    ∃ birinci ikinci, durum komut.kaynak1 = some birinci ∧ durum komut.kaynak2 = some ikinci ∧
      islemSonucu sinir komut.islem birinci ikinci = some sonuc ∧ yeni = durumYaz durum komut.yazilan sonuc := by
  unfold komutUygula at uygula
  cases h1 : durum komut.kaynak1 with
  | none => rw [h1] at uygula; simp at uygula
  | some birinci =>
      cases h2 : durum komut.kaynak2 with
      | none => rw [h1, h2] at uygula; simp at uygula
      | some ikinci =>
          rw [h1, h2] at uygula
          simp only [] at uygula
          cases h3 : islemSonucu sinir komut.islem birinci ikinci with
          | none => rw [h3] at uygula; simp at uygula
          | some bulunan =>
              rw [h3] at uygula
              simp only [Option.some.injEq, Prod.mk.injEq] at uygula
              obtain ⟨yeniEsit, sonucEsit⟩ := uygula
              subst sonucEsit
              exact ⟨birinci, ikinci, rfl, rfl, h3, yeniEsit.symm⟩

theorem ek_degeri_yeni (baslangic onek ek2 : List Nat) (z : Nat) :
    (baslangic ++ (onek ++ z :: ek2)).getD (baslangic.length + onek.length) 0 = z := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_append_right (Nat.le_add_right _ _)]
  have : baslangic.length + onek.length - baslangic.length = onek.length := by omega
  rw [this, List.getElem?_append_right (Nat.le_refl _)]
  simp

theorem oda_izleme_degismezi (vazife : Vazife) (komutlar : List Komut) (sonDurum : Durum) (ek : List Nat)
    (kosu : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek)) :
    ∀ adim, adim ≤ komutlar.length → ∃ durum onek,
      programCalistir vazife.sinir (komutlar.take adim) (durumBaslangic vazife) [] = some (durum, onek) ∧
      onek.length = adim ∧
      (∀ oda j, sahipZamani vazife.baslangic.length komutlar adim oda = some j →
          j < vazife.baslangic.length + adim ∧ durum oda = some ((vazife.baslangic ++ ek).getD j 0)) ∧
      (∀ oda, sahipZamani vazife.baslangic.length komutlar adim oda = none → durum oda = none) := by
  intro adim
  induction adim with
  | zero =>
      intro _
      have s0 : sahipZamani vazife.baslangic.length komutlar 0 = ilkSahip vazife.baslangic.length := by
        simp [sahipZamani, sahipIzle]
      refine ⟨durumBaslangic vazife, [], by simp [programCalistir], rfl, ?_, ?_⟩
      · intro oda j sahipli
        rw [s0] at sahipli
        unfold ilkSahip at sahipli
        by_cases kucuk : oda.val < vazife.baslangic.length
        · rw [if_pos kucuk] at sahipli
          have jEsit : oda.val = j := Option.some.inj sahipli
          subst jEsit
          refine ⟨by omega, ?_⟩
          unfold durumBaslangic
          rw [List.getElem?_eq_getElem kucuk]
          simp [List.getD_eq_getElem?_getD, List.getElem?_append_left kucuk, List.getElem?_eq_getElem kucuk]
        · rw [if_neg kucuk] at sahipli
          simp at sahipli
      · intro oda sahipsiz
        rw [s0] at sahipsiz
        unfold ilkSahip at sahipsiz
        by_cases kucuk : oda.val < vazife.baslangic.length
        · rw [if_pos kucuk] at sahipsiz
          simp at sahipsiz
        · unfold durumBaslangic
          exact List.getElem?_eq_none (by omega)
  | succ adim ilerle =>
      intro kisa
      obtain ⟨durum, onek, kosuOnce, uzun, sahipli, sahipsiz⟩ := ilerle (by omega)
      obtain ⟨yeni, z, ek2, uygula, kosuYeni, ekEsit⟩ :=
        komut_adimi vazife komutlar sonDurum ek kosu adim kisa durum onek kosuOnce
      obtain ⟨_, _, _, _, _, yeniEsit⟩ := komut_uygula_ayrisimi _ _ _ _ _ uygula
      have adimEsit := sahip_zamani_adim vazife.baslangic.length komutlar adim kisa
      refine ⟨yeni, onek ++ [z], kosuYeni, by simp [uzun], ?_, ?_⟩
      · intro oda j h
        rw [adimEsit] at h
        simp only [] at h
        by_cases yaz : oda = (komutlar[adim]'kisa).yazilan
        · rw [if_pos yaz] at h
          have jEsit : vazife.baslangic.length + adim = j := Option.some.inj h
          subst jEsit
          refine ⟨by omega, ?_⟩
          rw [yeniEsit]
          unfold durumYaz
          rw [if_pos yaz, ekEsit, ← uzun, ek_degeri_yeni]
        · rw [if_neg yaz] at h
          obtain ⟨kucuk, deger⟩ := sahipli oda j h
          refine ⟨by omega, ?_⟩
          rw [yeniEsit]
          unfold durumYaz
          rw [if_neg yaz]
          exact deger
      · intro oda h
        rw [adimEsit] at h
        simp only [] at h
        by_cases yaz : oda = (komutlar[adim]'kisa).yazilan
        · rw [if_pos yaz] at h
          simp at h
        · rw [if_neg yaz] at h
          rw [yeniEsit]
          unfold durumYaz
          rw [if_neg yaz]
          exact sahipsiz oda h

theorem sahip_kalicidir (ilkSayi : Nat) (komutlar : List Komut) (adim : Nat) :
    ∀ ileri, adim + 1 + ileri ≤ komutlar.length → ∀ oda j,
      sahipZamani ilkSayi komutlar (adim + 1 + ileri) oda = some j → j < ilkSayi + adim + 1 →
        sahipZamani ilkSayi komutlar (adim + 1) oda = some j := by
  intro ileri
  induction ileri with
  | zero => intro _ oda j h _; simpa using h
  | succ ileri ilerle =>
      intro kisa oda j h kucuk
      have adimKisa : adim + 1 + ileri < komutlar.length := by omega
      have e : adim + 1 + (ileri + 1) = (adim + 1 + ileri) + 1 := by omega
      rw [e, sahip_zamani_adim ilkSayi komutlar (adim + 1 + ileri) adimKisa] at h
      simp only [] at h
      by_cases yaz : oda = (komutlar[adim + 1 + ileri]'adimKisa).yazilan
      · rw [if_pos yaz] at h
        have := Option.some.inj h
        omega
      · rw [if_neg yaz] at h
        exact ilerle (by omega) oda j h kucuk

theorem komut_atalari (vazife : Vazife) (komutlar : List Komut) (sonDurum : Durum) (ek : List Nat)
    (kosu : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek))
    (adim : Nat) (kisa : adim < komutlar.length) :
    ∃ birinciAta ikinciAta,
      sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak1 = some birinciAta ∧
      sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak2 = some ikinciAta ∧
      birinciAta < vazife.baslangic.length + adim ∧ ikinciAta < vazife.baslangic.length + adim ∧
      KaideUc vazife.sinir (komutlar[adim]'kisa).islem
        ((vazife.baslangic ++ ek).getD birinciAta 0) ((vazife.baslangic ++ ek).getD ikinciAta 0)
        ((vazife.baslangic ++ ek).getD (vazife.baslangic.length + adim) 0) := by
  obtain ⟨durum, onek, kosuOnce, uzun, sahipli, sahipsiz⟩ :=
    oda_izleme_degismezi vazife komutlar sonDurum ek kosu adim (by omega)
  obtain ⟨yeni, z, ek2, uygula, _, ekEsit⟩ :=
    komut_adimi vazife komutlar sonDurum ek kosu adim kisa durum onek kosuOnce
  obtain ⟨birinci, ikinci, d1, d2, islem, _⟩ := komut_uygula_ayrisimi _ _ _ _ _ uygula
  have birinciVar : ∃ j, sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak1 = some j := by
    cases h : sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak1 with
    | none => have := sahipsiz _ h; rw [d1] at this; simp at this
    | some j => exact ⟨j, rfl⟩
  have ikinciVar : ∃ j, sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak2 = some j := by
    cases h : sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak2 with
    | none => have := sahipsiz _ h; rw [d2] at this; simp at this
    | some j => exact ⟨j, rfl⟩
  obtain ⟨j1, h1⟩ := birinciVar
  obtain ⟨j2, h2⟩ := ikinciVar
  obtain ⟨k1, v1⟩ := sahipli _ _ h1
  obtain ⟨k2, v2⟩ := sahipli _ _ h2
  rw [d1] at v1
  rw [d2] at v2
  have e1 : birinci = (vazife.baslangic ++ ek).getD j1 0 := Option.some.inj v1
  have e2 : ikinci = (vazife.baslangic ++ ek).getD j2 0 := Option.some.inj v2
  have hz : (vazife.baslangic ++ ek).getD (vazife.baslangic.length + adim) 0 = z := by
    rw [ekEsit, ← uzun]
    exact ek_degeri_yeni _ _ _ _
  refine ⟨j1, j2, h1, h2, k1, k2, ?_⟩
  rw [hz, ← e1, ← e2]
  exact (islemSonucu_kaide_uc _ _ _ _ _).mp islem

def komutAgi (vazife : Vazife) (komutlar : List Komut) : UretimAginiTarifi where
  baslangicSayisi := vazife.baslangic.length
  uretimSayisi := komutlar.length
  islem := fun dugum => match komutlar[dugum - vazife.baslangic.length]? with
    | some komut => komut.islem
    | none => Islem.topla
  birinciAta := fun dugum => match komutlar[dugum - vazife.baslangic.length]? with
    | some komut => (sahipZamani vazife.baslangic.length komutlar (dugum - vazife.baslangic.length) komut.kaynak1).getD 0
    | none => 0
  ikinciAta := fun dugum => match komutlar[dugum - vazife.baslangic.length]? with
    | some komut => (sahipZamani vazife.baslangic.length komutlar (dugum - vazife.baslangic.length) komut.kaynak2).getD 0
    | none => 0

theorem komut_agi_islem (vazife : Vazife) (komutlar : List Komut) (adim : Nat) (kisa : adim < komutlar.length) :
    (komutAgi vazife komutlar).islem (vazife.baslangic.length + adim) = (komutlar[adim]'kisa).islem := by
  simp [komutAgi, List.getElem?_eq_getElem kisa]

theorem komut_agi_birinci (vazife : Vazife) (komutlar : List Komut) (adim : Nat) (kisa : adim < komutlar.length) :
    (komutAgi vazife komutlar).birinciAta (vazife.baslangic.length + adim) =
      (sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak1).getD 0 := by
  simp [komutAgi, List.getElem?_eq_getElem kisa]

theorem komut_agi_ikinci (vazife : Vazife) (komutlar : List Komut) (adim : Nat) (kisa : adim < komutlar.length) :
    (komutAgi vazife komutlar).ikinciAta (vazife.baslangic.length + adim) =
      (sahipZamani vazife.baslangic.length komutlar adim (komutlar[adim]'kisa).kaynak2).getD 0 := by
  simp [komutAgi, List.getElem?_eq_getElem kisa]

theorem yuklu_sayisi_dar (yuklu : List Nat) (tekrarsiz : yuklu.Nodup) (sahip : Oda → Option Nat)
    (yazilan : Oda) (yazilanDeger : Nat) (yazilanSahip : sahip yazilan = some yazilanDeger)
    (yazilanDisarida : yazilanDeger ∉ yuklu)
    (kapsar : ∀ dugum, dugum ∈ yuklu → ∃ oda, sahip oda = some dugum) : yuklu.length < 48 := by
  have altKume : yuklu ⊆ ((List.finRange 48).filter (fun oda => match sahip oda with
      | some dugum => decide (dugum ∈ yuklu)
      | none => false)).map (fun oda => (sahip oda).getD 0) := by
    intro dugum uye
    obtain ⟨oda, sahipli⟩ := kapsar dugum uye
    apply List.mem_map.mpr
    refine ⟨oda, List.mem_filter.mpr ⟨List.mem_finRange oda, ?_⟩, ?_⟩
    · rw [sahipli]; simp [uye]
    · rw [sahipli]; rfl
  have kucuk := List.Nodup.length_le_of_subset tekrarsiz altKume
  rw [List.length_map] at kucuk
  have eksik : ((List.finRange 48).filter (fun oda => match sahip oda with
      | some dugum => decide (dugum ∈ yuklu)
      | none => false)).length < (List.finRange 48).length := by
    apply List.length_filter_lt_length_iff_exists.mpr
    refine ⟨yazilan, List.mem_finRange yazilan, ?_⟩
    intro sart
    rw [yazilanSahip] at sart
    simp only [decide_eq_true_eq] at sart
    exact yazilanDisarida sart
  rw [List.length_finRange] at eksik
  omega

theorem oda_eleme_genel_gerek (vazife : Vazife) (komutlar : List Komut)
    (gecerli : gecerliCozum vazife komutlar = true) :
    ∃ deger : Nat → Nat, AgGecerli vazife.sinir (komutAgi vazife komutlar) deger ∧
      BaslangicDegerleri (komutAgi vazife komutlar) deger vazife.baslangic ∧
      HedefKapsar (komutAgi vazife komutlar) deger vazife.hedef ∧
      GenislikSarti (komutAgi vazife komutlar) := by
  obtain ⟨sonDurum, ek, vazifeTamam, _, kosu, kapsama⟩ := gecerli_kosusu vazife komutlar gecerli
  obtain ⟨ekSon, ekEsit, ekUzun⟩ := program_calistir_oneki vazife.sinir komutlar _ _ [] ek kosu
  have ekUzunluk : ek.length = komutlar.length := by rw [ekEsit]; simpa using ekUzun
  have ilkSigar : vazife.baslangic.length ≤ 48 := by
    unfold vazifeGecerli at vazifeTamam
    simp only [Bool.and_eq_true, decide_eq_true_eq] at vazifeTamam
    exact vazifeTamam.1.1.1.2.2
  refine ⟨fun dugum => (vazife.baslangic ++ ek).getD dugum 0, ?_, ?_, ?_, ?_⟩
  · intro dugum alt ust
    have alt' : vazife.baslangic.length ≤ dugum := alt
    have ust' : dugum < vazife.baslangic.length + komutlar.length := ust
    obtain ⟨adim, rfl⟩ : ∃ adim, dugum = vazife.baslangic.length + adim := ⟨dugum - vazife.baslangic.length, by omega⟩
    have kisa : adim < komutlar.length := by omega
    obtain ⟨j1, j2, h1, h2, k1, k2, kaide⟩ := komut_atalari vazife komutlar sonDurum ek kosu adim kisa
    refine ⟨?_, ?_, ?_⟩
    · rw [komut_agi_birinci vazife komutlar adim kisa, h1]; exact k1
    · rw [komut_agi_ikinci vazife komutlar adim kisa, h2]; exact k2
    · rw [komut_agi_islem vazife komutlar adim kisa, komut_agi_birinci vazife komutlar adim kisa,
        komut_agi_ikinci vazife komutlar adim kisa, h1, h2]
      exact kaide
  · refine ⟨rfl, ?_⟩
    intro sira kucuk
    simp [List.getD_eq_getElem?_getD, List.getElem?_append_left kucuk]
  · intro istenen uye
    rcases kapsama istenen uye with ilkte | ekte
    · obtain ⟨sira, kucuk, esit⟩ := List.getElem_of_mem ilkte
      refine ⟨sira, ?_, ?_⟩
      · show sira < vazife.baslangic.length + komutlar.length
        omega
      · simp [List.getD_eq_getElem?_getD, List.getElem?_append_left kucuk, List.getElem?_eq_getElem kucuk, esit]
    · obtain ⟨sira, kucuk, esit⟩ := List.getElem_of_mem ekte
      refine ⟨vazife.baslangic.length + sira, ?_, ?_⟩
      · show vazife.baslangic.length + sira < vazife.baslangic.length + komutlar.length
        omega
      · show (vazife.baslangic ++ ek).getD (vazife.baslangic.length + sira) 0 = istenen
        rw [List.getD_eq_getElem?_getD, List.getElem?_append_right (Nat.le_add_right _ _)]
        simp [List.getElem?_eq_getElem kucuk, esit]
  · refine ⟨ilkSigar, ?_⟩
    intro adim kisa'
    have kisa : adim < komutlar.length := kisa'
    have tekrarsiz : (YukluDugumler (komutAgi vazife komutlar) (vazife.baslangic.length + adim) (adim + 1)).Nodup := by
      unfold YukluDugumler
      exact List.Pairwise.filter _ List.nodup_range
    have adimEsit := sahip_zamani_adim vazife.baslangic.length komutlar adim kisa
    apply yuklu_sayisi_dar _ tekrarsiz (sahipZamani vazife.baslangic.length komutlar (adim + 1))
      (komutlar[adim]'kisa).yazilan (vazife.baslangic.length + adim)
    · rw [adimEsit]; simp
    · intro uye
      have := ((yuklu_dugum_iff _ _ _ _).mp uye).1
      exact Nat.lt_irrefl _ this
    · intro dugum uye
      obtain ⟨dugumKucuk, kullanilir⟩ := (yuklu_dugum_iff _ _ _ _).mp uye
      obtain ⟨komut, komutKisa, komutSon, ata⟩ := (sonradan_kullanilir_iff _ _ _).mp kullanilir
      have komutKisa' : komut < komutlar.length := komutKisa
      have ata' : (komutAgi vazife komutlar).birinciAta (vazife.baslangic.length + komut) = dugum ∨
          (komutAgi vazife komutlar).ikinciAta (vazife.baslangic.length + komut) = dugum := ata
      obtain ⟨j1, j2, h1, h2, _, _, _⟩ := komut_atalari vazife komutlar sonDurum ek kosu komut komutKisa'
      have ileriEsit : adim + 1 + (komut - (adim + 1)) = komut := by omega
      have kalici := sahip_kalicidir vazife.baslangic.length komutlar adim (komut - (adim + 1)) (by omega)
      rw [ileriEsit] at kalici
      rcases ata' with birinci | ikinci
      · rw [komut_agi_birinci vazife komutlar komut komutKisa', h1] at birinci
        have esit : j1 = dugum := birinci
        subst esit
        exact ⟨_, kalici _ _ h1 (by omega)⟩
      · rw [komut_agi_ikinci vazife komutlar komut komutKisa', h2] at ikinci
        have esit : j2 = dugum := ikinci
        subst esit
        exact ⟨_, kalici _ _ h2 (by omega)⟩

def OdaToplami (fonksiyon : Oda → Int) : Int := ((List.finRange 48).map fonksiyon).sum

def carpimListesi : List Int → Int
  | [] => 1
  | bas :: kalan => bas * carpimListesi kalan

theorem carpim_listesi_sifir (liste : List Int) (sifirVar : 0 ∈ liste) : carpimListesi liste = 0 := by
  induction liste with
  | nil => cases sifirVar
  | cons bas kalan ilerle =>
      unfold carpimListesi
      rcases List.mem_cons.mp sifirVar with esit | uye
      · rw [← esit]; simp
      · rw [ilerle uye]; simp

theorem carpim_listesi_sifir_ters (liste : List Int) (sifir : carpimListesi liste = 0) : 0 ∈ liste := by
  induction liste with
  | nil => simp [carpimListesi] at sifir
  | cons bas kalan ilerle =>
      unfold carpimListesi at sifir
      rcases Int.mul_eq_zero.mp sifir with esit | esit
      · rw [esit]; exact List.mem_cons_self ..
      · exact List.mem_cons_of_mem _ (ilerle esit)

theorem sifir_toplami_tam (liste : List Oda) (f : Oda → Int) (hepsi : ∀ x, x ∈ liste → f x = 0) :
    (liste.map f).sum = 0 := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rw [hepsi bas (List.mem_cons_self ..), ilerle (fun x uye => hepsi x (List.mem_cons_of_mem _ uye))]
      simp

theorem toplam_negatif_degil (anahtar : Oda → Int) (ikili : ∀ oda, anahtar oda = 0 ∨ anahtar oda = 1) :
    ∀ liste : List Oda, 0 ≤ (liste.map anahtar).sum := by
  intro liste
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rcases ikili bas with e | e <;> rw [e] <;> omega
theorem hepsi_sifir_cikar (anahtar : Oda → Int) (ikili : ∀ oda, anahtar oda = 0 ∨ anahtar oda = 1) :
    ∀ liste : List Oda, (liste.map anahtar).sum = 0 → ∀ oda, oda ∈ liste → anahtar oda = 0 := by
  intro liste
  induction liste with
  | nil => intro _ oda uye; cases uye
  | cons bas kalan ilerle =>
      intro h oda uye
      simp only [List.map_cons, List.sum_cons] at h
      rcases ikili bas with sifir | bir
      · rw [sifir] at h
        rcases List.mem_cons.mp uye with e | u
        · rw [e]; exact sifir
        · exact ilerle (by omega) oda u
      · rw [bir] at h
        have negatif : 0 ≤ (kalan.map anahtar).sum := toplam_negatif_degil anahtar ikili kalan
        omega


theorem gosterge_toplami (liste : List Oda) (tekrarsiz : liste.Nodup) (yer : Oda) (var : yer ∈ liste)
    (deger : Oda → Int) :
    (liste.map (fun oda => if oda = yer then deger oda else 0)).sum = deger yer := by
  induction liste with
  | nil => cases var
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      have kalanTekrarsiz := (List.nodup_cons.mp tekrarsiz).2
      have basKalanda := (List.nodup_cons.mp tekrarsiz).1
      by_cases esit : bas = yer
      · subst esit
        have sifir : (kalan.map (fun oda => if oda = bas then deger oda else 0)).sum = 0 := by
          apply sifir_toplami_tam
          intro x uye
          have farkli : x ≠ bas := fun e => basKalanda (e ▸ uye)
          simp [farkli]
        rw [sifir]; simp
      · have yerKalanda : yer ∈ kalan := by
          rcases List.mem_cons.mp var with e | u
          · exact absurd e.symm esit
          · exact u
        rw [ilerle kalanTekrarsiz yerKalanda]
        simp [esit]

theorem oda_toplami_gosterge (yer : Oda) (deger : Oda → Int) :
    OdaToplami (fun oda => if oda = yer then deger oda else 0) = deger yer :=
  gosterge_toplami _ (List.nodup_finRange 48) yer (List.mem_finRange yer) deger

theorem tek_bir_liste (anahtar : Oda → Int) (ikili : ∀ oda, anahtar oda = 0 ∨ anahtar oda = 1) :
    ∀ liste : List Oda, (liste.map anahtar).sum = 1 →
      ∃ secili, secili ∈ liste ∧ anahtar secili = 1 ∧ ∀ oda, oda ∈ liste → oda ≠ secili → anahtar oda = 0 := by
  intro liste
  induction liste with
  | nil => intro h; simp at h
  | cons bas kalan ilerle =>
      intro h
      simp only [List.map_cons, List.sum_cons] at h
      rcases ikili bas with sifir | bir
      · rw [sifir] at h
        obtain ⟨secili, uye, deger, digerleri⟩ := ilerle (by omega)
        refine ⟨secili, List.mem_cons_of_mem _ uye, deger, ?_⟩
        intro oda odaUye farkli
        rcases List.mem_cons.mp odaUye with e | u
        · rw [e]; exact sifir
        · exact digerleri oda u farkli
      · rw [bir] at h
        have kalanSifir : (kalan.map anahtar).sum = 0 := by omega
        refine ⟨bas, List.mem_cons_self .., bir, ?_⟩
        intro oda odaUye farkli
        rcases List.mem_cons.mp odaUye with e | u
        · exact absurd e farkli
        · exact hepsi_sifir_cikar anahtar ikili kalan kalanSifir oda u

structure DenklemDegiskenleri where
  deger : Nat → Oda → Int
  dolu : Nat → Oda → Int
  oku1 : Nat → Oda → Int
  oku2 : Nat → Oda → Int
  yaz : Nat → Oda → Int
  topla : Nat → Int
  cikar : Nat → Int
  carp : Nat → Int
  bol : Nat → Int
  birinci : Nat → Int
  ikinci : Nat → Int
  sonuc : Nat → Int

def IkiliAnahtar (anahtar : Int) : Prop := anahtar * anahtar - anahtar = 0

theorem ikili_anahtar_iff (anahtar : Int) : IkiliAnahtar anahtar ↔ anahtar = 0 ∨ anahtar = 1 := by
  unfold IkiliAnahtar
  constructor
  · intro h
    have carpim : anahtar * (anahtar - 1) = 0 := by rw [Int.mul_sub, Int.mul_one]; exact h
    rcases Int.mul_eq_zero.mp carpim with e | e
    · exact Or.inl e
    · exact Or.inr (by omega)
  · intro h
    rcases h with e | e <;> rw [e] <;> decide

theorem ikili_eger (kosul : Prop) [Decidable kosul] : IkiliAnahtar (if kosul then 1 else 0) := by
  by_cases h : kosul <;> simp [h, IkiliAnahtar]

def DenklemSistemi (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri) : Prop :=
  (∀ oda : Oda,
    (oda.val < vazife.baslangic.length →
      d.deger 0 oda = ((vazife.baslangic.getD oda.val 0 : Nat) : Int) ∧ d.dolu 0 oda = 1) ∧
    (vazife.baslangic.length ≤ oda.val → d.deger 0 oda = 0 ∧ d.dolu 0 oda = 0)) ∧
  (∀ zaman, zaman ≤ sure → ∀ oda, IkiliAnahtar (d.dolu zaman oda)) ∧
  (∀ zaman, 1 ≤ zaman → zaman ≤ sure →
    (∀ oda, IkiliAnahtar (d.oku1 zaman oda) ∧ IkiliAnahtar (d.oku2 zaman oda) ∧ IkiliAnahtar (d.yaz zaman oda)) ∧
    IkiliAnahtar (d.topla zaman) ∧ IkiliAnahtar (d.cikar zaman) ∧ IkiliAnahtar (d.carp zaman) ∧
    IkiliAnahtar (d.bol zaman) ∧
    OdaToplami (d.oku1 zaman) = 1 ∧ OdaToplami (d.oku2 zaman) = 1 ∧ OdaToplami (d.yaz zaman) = 1 ∧
    (∀ oda, d.oku1 zaman oda * (1 - d.dolu (zaman - 1) oda) = 0) ∧
    (∀ oda, d.oku2 zaman oda * (1 - d.dolu (zaman - 1) oda) = 0) ∧
    d.birinci zaman = OdaToplami (fun oda => d.oku1 zaman oda * d.deger (zaman - 1) oda) ∧
    d.ikinci zaman = OdaToplami (fun oda => d.oku2 zaman oda * d.deger (zaman - 1) oda) ∧
    d.topla zaman + d.cikar zaman + d.carp zaman + d.bol zaman = 1 ∧
    d.topla zaman * (d.sonuc zaman - d.birinci zaman - d.ikinci zaman) +
      d.cikar zaman * (d.sonuc zaman + d.ikinci zaman - d.birinci zaman) +
      d.carp zaman * (d.sonuc zaman - d.birinci zaman * d.ikinci zaman) +
      d.bol zaman * (d.sonuc zaman * d.ikinci zaman - d.birinci zaman) = 0 ∧
    1 ≤ d.sonuc zaman ∧ d.sonuc zaman ≤ vazife.sinir ∧
    (∀ oda, d.deger zaman oda = (1 - d.yaz zaman oda) * d.deger (zaman - 1) oda + d.yaz zaman oda * d.sonuc zaman ∧
      d.dolu zaman oda = d.dolu (zaman - 1) oda + d.yaz zaman oda * (1 - d.dolu (zaman - 1) oda))) ∧
  (∀ istenen, istenen ∈ vazife.hedef → istenen ∉ vazife.baslangic →
    carpimListesi ((List.range sure).map (fun sira => d.sonuc (sira + 1) - (istenen : Int))) = 0)

def durumZamani (vazife : Vazife) (komutlar : List Komut) (zaman : Nat) : Durum :=
  match programCalistir vazife.sinir (komutlar.take zaman) (durumBaslangic vazife) [] with
  | some (durum, _) => durum
  | none => durumBaslangic vazife

theorem durum_zamani_sifir (vazife : Vazife) (komutlar : List Komut) :
    durumZamani vazife komutlar 0 = durumBaslangic vazife := by
  simp [durumZamani, programCalistir]

theorem ek_degeri_adim (onek ek2 : List Nat) (z : Nat) :
    (onek ++ z :: ek2).getD onek.length 0 = z := by
  rw [List.getD_eq_getElem?_getD, List.getElem?_append_right (Nat.le_refl _)]
  simp

theorem adim_olgusu (vazife : Vazife) (komutlar : List Komut) (sonDurum : Durum) (ek : List Nat)
    (kosu : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek))
    (adim : Nat) (kisa : adim < komutlar.length) :
    ∃ birinci ikinci sonuc,
      durumZamani vazife komutlar adim (komutlar[adim]'kisa).kaynak1 = some birinci ∧
      durumZamani vazife komutlar adim (komutlar[adim]'kisa).kaynak2 = some ikinci ∧
      islemSonucu vazife.sinir (komutlar[adim]'kisa).islem birinci ikinci = some sonuc ∧
      durumZamani vazife komutlar (adim + 1) =
        durumYaz (durumZamani vazife komutlar adim) (komutlar[adim]'kisa).yazilan sonuc ∧
      ek.getD adim 0 = sonuc := by
  obtain ⟨durum, onek, kosuOnce, uzun, _, _⟩ :=
    oda_izleme_degismezi vazife komutlar sonDurum ek kosu adim (by omega)
  obtain ⟨yeni, z, ek2, uygula, kosuYeni, ekEsit⟩ :=
    komut_adimi vazife komutlar sonDurum ek kosu adim kisa durum onek kosuOnce
  obtain ⟨birinci, ikinci, d1, d2, islem, yeniEsit⟩ := komut_uygula_ayrisimi _ _ _ _ _ uygula
  have bugun : durumZamani vazife komutlar adim = durum := by simp [durumZamani, kosuOnce]
  have yarin : durumZamani vazife komutlar (adim + 1) = yeni := by simp [durumZamani, kosuYeni]
  refine ⟨birinci, ikinci, z, ?_, ?_, islem, ?_, ?_⟩
  · rw [bugun]; exact d1
  · rw [bugun]; exact d2
  · rw [yarin, bugun]; exact yeniEsit
  · rw [ekEsit, ← uzun]; exact ek_degeri_adim _ _ _

def komutYedegi : Komut := ⟨Islem.topla, 0, 0, 0⟩

def komutZamani (komutlar : List Komut) (zaman : Nat) : Komut := (komutlar[zaman - 1]?).getD komutYedegi

theorem komut_zamani_esit (komutlar : List Komut) (adim : Nat) (kisa : adim < komutlar.length) :
    komutZamani komutlar (adim + 1) = komutlar[adim]'kisa := by
  simp [komutZamani, List.getElem?_eq_getElem kisa]

def programDenklemleri (vazife : Vazife) (komutlar : List Komut) (ek : List Nat) : DenklemDegiskenleri where
  deger := fun zaman oda => (((durumZamani vazife komutlar zaman oda).getD 0 : Nat) : Int)
  dolu := fun zaman oda => if (durumZamani vazife komutlar zaman oda).isSome then 1 else 0
  oku1 := fun zaman oda => if oda = (komutZamani komutlar zaman).kaynak1 then 1 else 0
  oku2 := fun zaman oda => if oda = (komutZamani komutlar zaman).kaynak2 then 1 else 0
  yaz := fun zaman oda => if oda = (komutZamani komutlar zaman).yazilan then 1 else 0
  topla := fun zaman => if (komutZamani komutlar zaman).islem = Islem.topla then 1 else 0
  cikar := fun zaman => if (komutZamani komutlar zaman).islem = Islem.cikar then 1 else 0
  carp := fun zaman => if (komutZamani komutlar zaman).islem = Islem.carp then 1 else 0
  bol := fun zaman => if (komutZamani komutlar zaman).islem = Islem.bol then 1 else 0
  birinci := fun zaman =>
    (((durumZamani vazife komutlar (zaman - 1) (komutZamani komutlar zaman).kaynak1).getD 0 : Nat) : Int)
  ikinci := fun zaman =>
    (((durumZamani vazife komutlar (zaman - 1) (komutZamani komutlar zaman).kaynak2).getD 0 : Nat) : Int)
  sonuc := fun zaman => ((ek.getD (zaman - 1) 0 : Nat) : Int)

theorem denklem_cozumu_programdan (vazife : Vazife) (komutlar : List Komut)
    (gecerli : gecerliCozum vazife komutlar = true) :
    ∃ degiskenler, DenklemSistemi vazife komutlar.length degiskenler := by
  obtain ⟨sonDurum, ek, vazifeTamam, _, kosu, kapsama⟩ := gecerli_kosusu vazife komutlar gecerli
  obtain ⟨ekSon, ekEsit, ekUzun⟩ := program_calistir_oneki vazife.sinir komutlar _ _ [] ek kosu
  have ekUzunluk : ek.length = komutlar.length := by rw [ekEsit]; simpa using ekUzun
  refine ⟨programDenklemleri vazife komutlar ek, ?_, ?_, ?_, ?_⟩
  · intro oda
    refine ⟨?_, ?_⟩
    · intro kucuk
      refine ⟨?_, ?_⟩
      · show (((durumZamani vazife komutlar 0 oda).getD 0 : Nat) : Int) = _
        rw [durum_zamani_sifir]
        unfold durumBaslangic
        simp [List.getElem?_eq_getElem kucuk, List.getD_eq_getElem?_getD]
      · show (if (durumZamani vazife komutlar 0 oda).isSome then (1 : Int) else 0) = 1
        rw [durum_zamani_sifir]
        unfold durumBaslangic
        simp [List.getElem?_eq_getElem kucuk]
    · intro buyuk
      have yok : vazife.baslangic[oda.val]? = none := List.getElem?_eq_none buyuk
      refine ⟨?_, ?_⟩
      · show (((durumZamani vazife komutlar 0 oda).getD 0 : Nat) : Int) = 0
        rw [durum_zamani_sifir]
        unfold durumBaslangic
        rw [yok]; rfl
      · show (if (durumZamani vazife komutlar 0 oda).isSome then (1 : Int) else 0) = 0
        rw [durum_zamani_sifir]
        unfold durumBaslangic
        rw [yok]; rfl
  · intro zaman _ oda
    exact ikili_eger _
  · intro zaman alt ust
    obtain ⟨adim, rfl⟩ : ∃ adim, zaman = adim + 1 := ⟨zaman - 1, by omega⟩
    have kisa : adim < komutlar.length := by omega
    obtain ⟨birinci, ikinci, sonuc, d1, d2, islem, yeniEsit, ekDeger⟩ :=
      adim_olgusu vazife komutlar sonDurum ek kosu adim kisa
    have kz := komut_zamani_esit komutlar adim kisa
    have kaide := (islemSonucu_kaide_uc _ _ _ _ _).mp islem
    have ebirinci : (programDenklemleri vazife komutlar ek).birinci (adim + 1) = (birinci : Int) := by
      simp only [programDenklemleri, kz, Nat.add_sub_cancel, d1]; rfl
    have eikinci : (programDenklemleri vazife komutlar ek).ikinci (adim + 1) = (ikinci : Int) := by
      simp only [programDenklemleri, kz, Nat.add_sub_cancel, d2]; rfl
    have esonuc : (programDenklemleri vazife komutlar ek).sonuc (adim + 1) = (sonuc : Int) := by
      simp only [programDenklemleri, Nat.add_sub_cancel, ekDeger]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro oda
      simp only [programDenklemleri, kz]
      exact ⟨ikili_eger _, ikili_eger _, ikili_eger _⟩
    · simp only [programDenklemleri, kz]; exact ikili_eger _
    · simp only [programDenklemleri, kz]; exact ikili_eger _
    · simp only [programDenklemleri, kz]; exact ikili_eger _
    · simp only [programDenklemleri, kz]; exact ikili_eger _
    · show OdaToplami (fun oda => if oda = (komutZamani komutlar (adim + 1)).kaynak1 then (1 : Int) else 0) = 1
      exact oda_toplami_gosterge _ (fun _ => 1)
    · show OdaToplami (fun oda => if oda = (komutZamani komutlar (adim + 1)).kaynak2 then (1 : Int) else 0) = 1
      exact oda_toplami_gosterge _ (fun _ => 1)
    · show OdaToplami (fun oda => if oda = (komutZamani komutlar (adim + 1)).yazilan then (1 : Int) else 0) = 1
      exact oda_toplami_gosterge _ (fun _ => 1)
    · intro oda
      simp only [programDenklemleri, kz, Nat.add_sub_cancel]
      by_cases e : oda = (komutlar[adim]'kisa).kaynak1
      · subst e
        rw [d1]; simp
      · simp [e]
    · intro oda
      simp only [programDenklemleri, kz, Nat.add_sub_cancel]
      by_cases e : oda = (komutlar[adim]'kisa).kaynak2
      · subst e
        rw [d2]; simp
      · simp [e]
    · rw [ebirinci]
      have esit : (fun oda => (programDenklemleri vazife komutlar ek).oku1 (adim + 1) oda *
          (programDenklemleri vazife komutlar ek).deger (adim + 1 - 1) oda) =
          (fun oda => if oda = (komutlar[adim]'kisa).kaynak1 then
            (programDenklemleri vazife komutlar ek).deger adim oda else 0) := by
        funext oda
        simp only [programDenklemleri, kz, Nat.add_sub_cancel]
        by_cases e : oda = (komutlar[adim]'kisa).kaynak1 <;> simp [e]
      rw [esit, oda_toplami_gosterge]
      simp only [programDenklemleri, d1]; rfl
    · rw [eikinci]
      have esit : (fun oda => (programDenklemleri vazife komutlar ek).oku2 (adim + 1) oda *
          (programDenklemleri vazife komutlar ek).deger (adim + 1 - 1) oda) =
          (fun oda => if oda = (komutlar[adim]'kisa).kaynak2 then
            (programDenklemleri vazife komutlar ek).deger adim oda else 0) := by
        funext oda
        simp only [programDenklemleri, kz, Nat.add_sub_cancel]
        by_cases e : oda = (komutlar[adim]'kisa).kaynak2 <;> simp [e]
      rw [esit, oda_toplami_gosterge]
      simp only [programDenklemleri, d2]; rfl
    · simp only [programDenklemleri, kz]
      generalize (komutlar[adim]'kisa).islem = i
      cases i <;> simp
    · rw [ebirinci, eikinci, esonuc]
      simp only [programDenklemleri, kz]
      obtain ⟨alt1, ust1, kural⟩ := kaide
      cases hi : (komutlar[adim]'kisa).islem
      · rw [hi] at kural
        simp only [KaideUc] at kural
        have := kural.1
        simp
        omega
      · rw [hi] at kural
        have := kural.1
        simp
        omega
      · rw [hi] at kural
        have esit : (sonuc : Int) = (birinci : Int) * (ikinci : Int) := by exact_mod_cast kural.1
        simp
        rw [esit]; omega
      · rw [hi] at kural
        have esit : (sonuc : Int) * (ikinci : Int) = (birinci : Int) := by exact_mod_cast kural.1
        simp
        rw [esit]; omega
    · rw [esonuc]; exact_mod_cast kaide.1
    · rw [esonuc]; exact_mod_cast kaide.2.1
    · intro oda
      simp only [programDenklemleri, kz, Nat.add_sub_cancel, yeniEsit]
      unfold durumYaz
      have ekDeger' : ek[adim]?.getD 0 = sonuc := by
        rw [← List.getD_eq_getElem?_getD]; exact ekDeger
      by_cases e : oda = (komutlar[adim]'kisa).yazilan
      · simp [e, ekDeger']
        split <;> omega
      · simp [e]
  · intro istenen uye yok
    rcases kapsama istenen uye with ilkte | ekte
    · exact absurd ilkte yok
    · obtain ⟨sira, kucuk, esit⟩ := List.getElem_of_mem ekte
      apply carpim_listesi_sifir
      apply List.mem_map.mpr
      refine ⟨sira, List.mem_range.mpr (by omega), ?_⟩
      simp only [programDenklemleri, Nat.add_sub_cancel]
      simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem kucuk, esit]

def seciliOda (anahtar : Oda → Int) : Oda := ((List.finRange 48).find? (fun oda => anahtar oda == 1)).getD 0

theorem secili_oda_ozelligi (anahtar : Oda → Int) (ikili : ∀ oda, anahtar oda = 0 ∨ anahtar oda = 1)
    (toplam : OdaToplami anahtar = 1) :
    anahtar (seciliOda anahtar) = 1 ∧ ∀ oda, oda ≠ seciliOda anahtar → anahtar oda = 0 := by
  obtain ⟨secili, seciliUye, seciliBir, digerleri⟩ := tek_bir_liste anahtar ikili (List.finRange 48) toplam
  have bulunan : seciliOda anahtar = secili := by
    unfold seciliOda
    cases h : (List.finRange 48).find? (fun oda => anahtar oda == 1) with
    | none =>
        have := List.find?_eq_none.mp h secili seciliUye
        simp [seciliBir] at this
    | some x =>
        have sart := List.find?_some h
        simp only [beq_iff_eq] at sart
        by_cases e : x = secili
        · simp [e]
        · have := digerleri x (List.mem_finRange x) e
          omega
  rw [bulunan]
  exact ⟨seciliBir, fun oda farkli => digerleri oda (List.mem_finRange oda) farkli⟩

theorem anahtar_gosterge (anahtar : Oda → Int) (ikili : ∀ oda, anahtar oda = 0 ∨ anahtar oda = 1)
    (toplam : OdaToplami anahtar = 1) (oda : Oda) :
    anahtar oda = if oda = seciliOda anahtar then 1 else 0 := by
  obtain ⟨bir, sifir⟩ := secili_oda_ozelligi anahtar ikili toplam
  by_cases e : oda = seciliOda anahtar
  · rw [if_pos e, e]; exact bir
  · rw [if_neg e]; exact sifir oda e

def DenklemUyumu (d : DenklemDegiskenleri) (zaman : Nat) (durum : Durum) : Prop :=
  ∀ oda, (d.dolu zaman oda = 1 ∧ 1 ≤ d.deger zaman oda ∧ durum oda = some (d.deger zaman oda).toNat) ∨
    (d.dolu zaman oda = 0 ∧ d.deger zaman oda = 0 ∧ durum oda = none)

def denklemKomutu (d : DenklemDegiskenleri) (zaman : Nat) : Komut :=
  ⟨if d.topla zaman = 1 then Islem.topla else if d.cikar zaman = 1 then Islem.cikar
    else if d.carp zaman = 1 then Islem.carp else Islem.bol,
   seciliOda (d.oku1 zaman), seciliOda (d.oku2 zaman), seciliOda (d.yaz zaman)⟩

def denklemProgrami (d : DenklemDegiskenleri) (sure : Nat) : List Komut :=
  (List.range sure).map (fun sira => denklemKomutu d (sira + 1))

theorem denklem_adimi (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (sistem : DenklemSistemi vazife sure d) (adim : Nat) (kisa : adim < sure) (durum : Durum)
    (uyum : DenklemUyumu d adim durum) :
    komutUygula vazife.sinir durum (denklemKomutu d (adim + 1)) =
      some (durumYaz durum (seciliOda (d.yaz (adim + 1))) (d.sonuc (adim + 1)).toNat,
        (d.sonuc (adim + 1)).toNat) ∧
    DenklemUyumu d (adim + 1) (durumYaz durum (seciliOda (d.yaz (adim + 1))) (d.sonuc (adim + 1)).toNat) := by
  obtain ⟨_, _, birlesik, _⟩ := sistem
  obtain ⟨ikili, tI, cI, pI, bI, s1, s2, s3, d1k, d2k, birinciEsit, ikinciEsit, toplamBir, denklem, alt, ust, dEs⟩ :=
    birlesik (adim + 1) (by omega) (by omega)
  simp only [Nat.add_sub_cancel] at d1k d2k birinciEsit ikinciEsit dEs
  have ikili1 : ∀ oda, d.oku1 (adim + 1) oda = 0 ∨ d.oku1 (adim + 1) oda = 1 :=
    fun oda => (ikili_anahtar_iff _).mp (ikili oda).1
  have ikili2 : ∀ oda, d.oku2 (adim + 1) oda = 0 ∨ d.oku2 (adim + 1) oda = 1 :=
    fun oda => (ikili_anahtar_iff _).mp (ikili oda).2.1
  have ikili3 : ∀ oda, d.yaz (adim + 1) oda = 0 ∨ d.yaz (adim + 1) oda = 1 :=
    fun oda => (ikili_anahtar_iff _).mp (ikili oda).2.2
  have sel1 := secili_oda_ozelligi _ ikili1 s1
  have sel2 := secili_oda_ozelligi _ ikili2 s2
  have dolu1 : d.dolu adim (seciliOda (d.oku1 (adim + 1))) = 1 ∧
      1 ≤ d.deger adim (seciliOda (d.oku1 (adim + 1))) ∧
      durum (seciliOda (d.oku1 (adim + 1))) = some (d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat := by
    rcases uyum (seciliOda (d.oku1 (adim + 1))) with h | h
    · exact h
    · exfalso
      have := d1k (seciliOda (d.oku1 (adim + 1)))
      rw [sel1.1, h.1] at this
      omega
  have dolu2 : d.dolu adim (seciliOda (d.oku2 (adim + 1))) = 1 ∧
      1 ≤ d.deger adim (seciliOda (d.oku2 (adim + 1))) ∧
      durum (seciliOda (d.oku2 (adim + 1))) = some (d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat := by
    rcases uyum (seciliOda (d.oku2 (adim + 1))) with h | h
    · exact h
    · exfalso
      have := d2k (seciliOda (d.oku2 (adim + 1)))
      rw [sel2.1, h.1] at this
      omega
  have birinciDeger : d.birinci (adim + 1) = d.deger adim (seciliOda (d.oku1 (adim + 1))) := by
    rw [birinciEsit]
    have esit : (fun oda => d.oku1 (adim + 1) oda * d.deger adim oda) =
        fun oda => if oda = seciliOda (d.oku1 (adim + 1)) then d.deger adim oda else 0 := by
      funext oda
      rw [anahtar_gosterge _ ikili1 s1 oda]
      by_cases e : oda = seciliOda (d.oku1 (adim + 1)) <;> simp [e]
    rw [esit, oda_toplami_gosterge]
  have ikinciDeger : d.ikinci (adim + 1) = d.deger adim (seciliOda (d.oku2 (adim + 1))) := by
    rw [ikinciEsit]
    have esit : (fun oda => d.oku2 (adim + 1) oda * d.deger adim oda) =
        fun oda => if oda = seciliOda (d.oku2 (adim + 1)) then d.deger adim oda else 0 := by
      funext oda
      rw [anahtar_gosterge _ ikili2 s2 oda]
      by_cases e : oda = seciliOda (d.oku2 (adim + 1)) <;> simp [e]
    rw [esit, oda_toplami_gosterge]
  have hb1 : ((d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat : Int) =
      d.deger adim (seciliOda (d.oku1 (adim + 1))) := Int.toNat_of_nonneg (by omega)
  have hb2 : ((d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat : Int) =
      d.deger adim (seciliOda (d.oku2 (adim + 1))) := Int.toNat_of_nonneg (by omega)
  have hs : (((d.sonuc (adim + 1)).toNat : Nat) : Int) = d.sonuc (adim + 1) := Int.toNat_of_nonneg (by omega)
  have ht := (ikili_anahtar_iff _).mp tI
  have hc := (ikili_anahtar_iff _).mp cI
  have hp := (ikili_anahtar_iff _).mp pI
  have hb := (ikili_anahtar_iff _).mp bI
  have islemEsit : islemSonucu vazife.sinir (denklemKomutu d (adim + 1)).islem
      (d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat (d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat
      = some (d.sonuc (adim + 1)).toNat := by
    have operasyon : (d.topla (adim + 1) = 1 ∧ d.cikar (adim + 1) = 0 ∧ d.carp (adim + 1) = 0 ∧ d.bol (adim + 1) = 0) ∨
        (d.topla (adim + 1) = 0 ∧ d.cikar (adim + 1) = 1 ∧ d.carp (adim + 1) = 0 ∧ d.bol (adim + 1) = 0) ∨
        (d.topla (adim + 1) = 0 ∧ d.cikar (adim + 1) = 0 ∧ d.carp (adim + 1) = 1 ∧ d.bol (adim + 1) = 0) ∨
        (d.topla (adim + 1) = 0 ∧ d.cikar (adim + 1) = 0 ∧ d.carp (adim + 1) = 0 ∧ d.bol (adim + 1) = 1) := by
      omega
    rcases operasyon with ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩
    · have hi : (denklemKomutu d (adim + 1)).islem = Islem.topla := by simp [denklemKomutu, e1]
      rw [hi]
      apply (islemSonucu_kaide_uc _ _ _ _ _).mpr
      rw [e1, e2, e3, e4] at denklem
      simp only [KaideUc]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> omega
    · have hi : (denklemKomutu d (adim + 1)).islem = Islem.cikar := by simp [denklemKomutu, e1, e2]
      rw [hi]
      apply (islemSonucu_kaide_uc _ _ _ _ _).mpr
      rw [e1, e2, e3, e4] at denklem
      simp only [KaideUc]
      refine ⟨?_, ?_, ?_, ?_⟩ <;> omega
    · have hi : (denklemKomutu d (adim + 1)).islem = Islem.carp := by simp [denklemKomutu, e1, e2, e3]
      rw [hi]
      apply (islemSonucu_kaide_uc _ _ _ _ _).mpr
      rw [e1, e2, e3, e4] at denklem
      have eq1 : (((d.sonuc (adim + 1)).toNat : Nat) : Int) =
          ((d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat : Int) *
            ((d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat : Int) := by
        rw [hs, hb1, hb2, ← birinciDeger, ← ikinciDeger]
        omega
      have eqN : (d.sonuc (adim + 1)).toNat =
          (d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat * (d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat := by
        exact_mod_cast eq1
      simp only [KaideUc]
      refine ⟨?_, ?_, eqN, ?_⟩ <;> omega
    · have hi : (denklemKomutu d (adim + 1)).islem = Islem.bol := by simp [denklemKomutu, e1, e2, e3]
      rw [hi]
      apply (islemSonucu_kaide_uc _ _ _ _ _).mpr
      rw [e1, e2, e3, e4] at denklem
      have eq1 : (((d.sonuc (adim + 1)).toNat : Nat) : Int) *
          ((d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat : Int) =
          ((d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat : Int) := by
        rw [hs, hb1, hb2, ← birinciDeger, ← ikinciDeger]
        omega
      have eqN : (d.sonuc (adim + 1)).toNat * (d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat =
          (d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat := by
        exact_mod_cast eq1
      simp only [KaideUc]
      refine ⟨?_, ?_, eqN, ?_⟩ <;> omega
  have uygula : komutUygula vazife.sinir durum (denklemKomutu d (adim + 1)) =
      some (durumYaz durum (seciliOda (d.yaz (adim + 1))) (d.sonuc (adim + 1)).toNat,
        (d.sonuc (adim + 1)).toNat) := by
    have k1 : durum (denklemKomutu d (adim + 1)).kaynak1 =
        some (d.deger adim (seciliOda (d.oku1 (adim + 1)))).toNat := dolu1.2.2
    have k2 : durum (denklemKomutu d (adim + 1)).kaynak2 =
        some (d.deger adim (seciliOda (d.oku2 (adim + 1)))).toNat := dolu2.2.2
    unfold komutUygula
    rw [k1, k2]
    simp only []
    rw [islemEsit]
    rfl
  refine ⟨uygula, ?_⟩
  intro oda
  have yaz := anahtar_gosterge _ ikili3 s3 oda
  obtain ⟨dg, dl⟩ := dEs oda
  by_cases e : oda = seciliOda (d.yaz (adim + 1))
  · rw [if_pos e] at yaz
    rw [yaz] at dg dl
    left
    refine ⟨by omega, by omega, ?_⟩
    unfold durumYaz
    rw [if_pos e]
    have : d.deger (adim + 1) oda = d.sonuc (adim + 1) := by omega
    rw [this]
  · rw [if_neg e] at yaz
    rw [yaz] at dg dl
    have dgs : d.deger (adim + 1) oda = d.deger adim oda := by omega
    have dls : d.dolu (adim + 1) oda = d.dolu adim oda := by omega
    unfold durumYaz
    rw [if_neg e, dgs, dls]
    exact uyum oda

theorem baslangic_pozitif (vazife : Vazife) (vazifeTamam : vazifeGecerli vazife = true)
    (sira : Nat) (kisa : sira < vazife.baslangic.length) : 1 ≤ vazife.baslangic[sira] := by
  unfold vazifeGecerli at vazifeTamam
  simp only [Bool.and_eq_true, decide_eq_true_eq] at vazifeTamam
  have hepsi := vazifeTamam.1.1.2
  have uye : vazife.baslangic[sira] ∈ vazife.baslangic := List.getElem_mem kisa
  have evrende := List.all_eq_true.mp hepsi _ uye
  unfold evrendeMi at evrende
  simp only [decide_eq_true_eq] at evrende
  exact evrende.1

theorem denklem_programi_kosusu (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (vazifeTamam : vazifeGecerli vazife = true) (sistem : DenklemSistemi vazife sure d) :
    ∀ adim, adim ≤ sure → ∃ durum,
      programCalistir vazife.sinir ((denklemProgrami d sure).take adim) (durumBaslangic vazife) [] =
        some (durum, (List.range adim).map (fun sira => (d.sonuc (sira + 1)).toNat)) ∧
      DenklemUyumu d adim durum := by
  intro adim
  induction adim with
  | zero =>
      intro _
      refine ⟨durumBaslangic vazife, by simp [programCalistir], ?_⟩
      intro oda
      obtain ⟨baslangicSart, _⟩ := sistem
      obtain ⟨kucukSart, buyukSart⟩ := baslangicSart oda
      by_cases kucuk : oda.val < vazife.baslangic.length
      · obtain ⟨degerEsit, doluEsit⟩ := kucukSart kucuk
        left
        have pozitif := baslangic_pozitif vazife vazifeTamam oda.val kucuk
        have getD : vazife.baslangic.getD oda.val 0 = vazife.baslangic[oda.val] := by
          simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem kucuk]
        rw [getD] at degerEsit
        refine ⟨doluEsit, by omega, ?_⟩
        rw [degerEsit]
        unfold durumBaslangic
        rw [List.getElem?_eq_getElem kucuk]
        simp
      · obtain ⟨degerEsit, doluEsit⟩ := buyukSart (by omega)
        right
        refine ⟨doluEsit, degerEsit, ?_⟩
        unfold durumBaslangic
        exact List.getElem?_eq_none (by omega)
  | succ adim ilerle =>
      intro kisa
      obtain ⟨durum, kosu, uyum⟩ := ilerle (by omega)
      obtain ⟨uygula, yeniUyum⟩ := denklem_adimi vazife sure d sistem adim (by omega) durum uyum
      have takeEsit : (denklemProgrami d sure).take (adim + 1) =
          (denklemProgrami d sure).take adim ++ [denklemKomutu d (adim + 1)] := by
        rw [List.take_add_one]
        have : (denklemProgrami d sure)[adim]? = some (denklemKomutu d (adim + 1)) := by
          unfold denklemProgrami
          simp [List.getElem?_map, List.getElem?_range, show adim < sure by omega]
        rw [this]; rfl
      refine ⟨_, ?_, yeniUyum⟩
      rw [takeEsit, program_calistir_birles, kosu]
      simp only [programCalistir, uygula]
      rw [List.range_succ, List.map_append]
      simp

theorem program_denklem_cozumunden (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (vazifeTamam : vazifeGecerli vazife = true) (sinirli : sure ≤ 4096)
    (sistem : DenklemSistemi vazife sure d) :
    ∃ komutlar, komutlar.length = sure ∧ gecerliCozum vazife komutlar = true := by
  have uzunluk : (denklemProgrami d sure).length = sure := by simp [denklemProgrami]
  obtain ⟨durum, kosu, _⟩ := denklem_programi_kosusu vazife sure d vazifeTamam sistem sure (Nat.le_refl _)
  rw [List.take_of_length_le (by omega)] at kosu
  refine ⟨denklemProgrami d sure, uzunluk, kosudan_gecerli vazife _ durum _ vazifeTamam (by omega) kosu ?_⟩
  intro istenen uye
  by_cases ilkte : istenen ∈ vazife.baslangic
  · exact Or.inl ilkte
  · right
    have sifir := sistem.2.2.2 istenen uye ilkte
    have uyeSifir := carpim_listesi_sifir_ters _ sifir
    obtain ⟨sira, siraUye, esit⟩ := List.mem_map.mp uyeSifir
    apply List.mem_map.mpr
    exact ⟨sira, siraUye, by omega⟩

theorem denklem_ve_program_denkligi (vazife : Vazife) (sure : Nat)
    (vazifeTamam : vazifeGecerli vazife = true) (sinirli : sure ≤ 4096) :
    (∃ komutlar, komutlar.length = sure ∧ gecerliCozum vazife komutlar = true) ↔
      ∃ degiskenler, DenklemSistemi vazife sure degiskenler := by
  constructor
  · rintro ⟨komutlar, uzunluk, gecerli⟩
    obtain ⟨degiskenler, sistem⟩ := denklem_cozumu_programdan vazife komutlar gecerli
    rw [uzunluk] at sistem
    exact ⟨degiskenler, sistem⟩
  · rintro ⟨degiskenler, sistem⟩
    exact program_denklem_cozumunden vazife sure degiskenler vazifeTamam sinirli sistem

theorem kare_negatif_degil (sayi : Int) : 0 ≤ sayi * sayi := by
  rw [← Int.natAbs_mul_self' sayi]
  exact Int.mul_nonneg (Int.natCast_nonneg _) (Int.natCast_nonneg _)

theorem kare_sifir_ise_sifir (sayi : Int) (sifir : sayi * sayi = 0) : sayi = 0 := by
  rcases Int.mul_eq_zero.mp sifir with e | e <;> exact e

def HataToplami (hatalar : List Int) : Int := (hatalar.map (fun hata => hata * hata)).sum

theorem hata_toplami_negatif_degil (hatalar : List Int) : 0 ≤ HataToplami hatalar := by
  induction hatalar with
  | nil => simp [HataToplami]
  | cons bas kalan ilerle =>
      unfold HataToplami at ilerle ⊢
      simp only [List.map_cons, List.sum_cons]
      have := kare_negatif_degil bas
      omega

theorem hata_toplami_sifir_iff (hatalar : List Int) :
    HataToplami hatalar = 0 ↔ ∀ hata, hata ∈ hatalar → hata = 0 := by
  induction hatalar with
  | nil => simp [HataToplami]
  | cons bas kalan ilerle =>
      have kalanNegatif := hata_toplami_negatif_degil kalan
      have basNegatif := kare_negatif_degil bas
      unfold HataToplami at ilerle kalanNegatif ⊢
      simp only [List.map_cons, List.sum_cons]
      constructor
      · intro h
        have basSifir : bas * bas = 0 := by omega
        have kalanSifir : (kalan.map (fun hata => hata * hata)).sum = 0 := by omega
        intro hata uye
        rcases List.mem_cons.mp uye with e | u
        · rw [e]; exact kare_sifir_ise_sifir bas basSifir
        · exact ilerle.mp kalanSifir hata u
      · intro h
        have basSifir : bas = 0 := h bas (List.mem_cons_self ..)
        have kalanSifir := ilerle.mpr (fun hata uye => h hata (List.mem_cons_of_mem _ uye))
        rw [basSifir, kalanSifir]; simp

theorem anahtar_hatasi_sifir_iff (anahtarlar : List Int) :
    HataToplami (anahtarlar.map (fun anahtar => anahtar * (1 - anahtar))) = 0 ↔
      ∀ anahtar, anahtar ∈ anahtarlar → anahtar = 0 ∨ anahtar = 1 := by
  rw [hata_toplami_sifir_iff]
  constructor
  · intro h anahtar uye
    have sifir := h _ (List.mem_map.mpr ⟨anahtar, uye, rfl⟩)
    rcases Int.mul_eq_zero.mp sifir with e | e
    · exact Or.inl e
    · exact Or.inr (by omega)
  · intro h hata uye
    obtain ⟨anahtar, anahtarUye, esit⟩ := List.mem_map.mp uye
    rw [← esit]
    rcases h anahtar anahtarUye with e | e <;> rw [e] <;> decide

def ikiliAtamalar : Nat → List (List Int)
  | 0 => [[]]
  | n + 1 => (ikiliAtamalar n).map (fun atama => 0 :: atama) ++ (ikiliAtamalar n).map (fun atama => 1 :: atama)

theorem ikili_atamalar_sayisi (n : Nat) : (ikiliAtamalar n).length = 2 ^ n := by
  induction n with
  | zero => rfl
  | succ n ilerle =>
      unfold ikiliAtamalar
      rw [List.length_append, List.length_map, List.length_map, ilerle, Nat.pow_succ]
      omega

theorem ikili_atamalar_tekrarsiz (n : Nat) : (ikiliAtamalar n).Nodup := by
  induction n with
  | zero => simp [ikiliAtamalar]
  | succ n ilerle =>
      unfold ikiliAtamalar
      rw [List.nodup_append]
      refine ⟨?_, ?_, ?_⟩
      · exact List.Pairwise.map _ (fun a b h hh => h (by simpa using hh)) ilerle
      · exact List.Pairwise.map _ (fun a b h hh => h (by simpa using hh)) ilerle
      · intro a ua b ub esit
        obtain ⟨x, _, ex⟩ := List.mem_map.mp ua
        obtain ⟨y, _, ey⟩ := List.mem_map.mp ub
        rw [← ex, ← ey] at esit
        simp at esit

theorem ikili_atamalar_sahte_cukur (n : Nat) :
    ∀ atama, atama ∈ ikiliAtamalar n →
      HataToplami (atama.map (fun anahtar => anahtar * (1 - anahtar))) = 0 := by
  intro atama uye
  rw [anahtar_hatasi_sifir_iff]
  induction n generalizing atama with
  | zero =>
      simp [ikiliAtamalar] at uye
      subst uye
      intro a ua; cases ua
  | succ n ilerle =>
      unfold ikiliAtamalar at uye
      rcases List.mem_append.mp uye with sol | sag
      · obtain ⟨kalan, kalanUye, esit⟩ := List.mem_map.mp sol
        rw [← esit]
        have := ilerle kalan kalanUye
        intro a ua
        rcases List.mem_cons.mp ua with e | u
        · exact Or.inl e
        · exact this a u
      · obtain ⟨kalan, kalanUye, esit⟩ := List.mem_map.mp sag
        rw [← esit]
        have := ilerle kalan kalanUye
        intro a ua
        rcases List.mem_cons.mp ua with e | u
        · exact Or.inr e
        · exact this a u

theorem toplam_ust_sinir (liste : List Nat) (f : Nat → Nat) (tavan : Nat) (sinirli : ∀ x, x ∈ liste → f x ≤ tavan) :
    (liste.map f).sum ≤ liste.length * tavan := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      have a := sinirli bas (List.mem_cons_self ..)
      have b := ilerle (fun x uye => sinirli x (List.mem_cons_of_mem _ uye))
      rw [Nat.succ_mul]
      omega

theorem adim_adaylari_sayisi_siniri (sinir : Nat) (liste : List Nat) :
    (adimAdaylari sinir liste).length ≤ 4 * liste.length * liste.length := by
  unfold adimAdaylari
  rw [List.length_flatMap]
  have ic : ∀ birinci, birinci ∈ liste →
      (liste.flatMap (fun ikinci => [Islem.topla, Islem.cikar, Islem.carp, Islem.bol].filterMap
        (fun islem => (islemSonucu sinir islem birinci ikinci).map
          (fun sonuc => (islem, birinci, ikinci, sonuc))))).length ≤ liste.length * 4 := by
    intro birinci _
    rw [List.length_flatMap]
    have := toplam_ust_sinir liste (fun ikinci => ([Islem.topla, Islem.cikar, Islem.carp, Islem.bol].filterMap
        (fun islem => (islemSonucu sinir islem birinci ikinci).map
          (fun sonuc => (islem, birinci, ikinci, sonuc)))).length) 4
      (fun ikinci _ => List.length_filterMap_le _ _)
    exact this
  have := toplam_ust_sinir liste (fun birinci => (liste.flatMap (fun ikinci =>
      [Islem.topla, Islem.cikar, Islem.carp, Islem.bol].filterMap
        (fun islem => (islemSonucu sinir islem birinci ikinci).map
          (fun sonuc => (islem, birinci, ikinci, sonuc))))).length) (liste.length * 4) ic
  calc _ ≤ liste.length * (liste.length * 4) := this
    _ = 4 * liste.length * liste.length := by ac_rfl

def kabaKuvvetSayisi : Nat → Nat → Nat
  | _, 0 => 1
  | eleman, adim + 1 => 4 * eleman * eleman * kabaKuvvetSayisi (eleman + 1) adim

theorem kaba_kuvvet_alt_siniri (adim : Nat) : ∀ eleman, 1 ≤ eleman → 4 ^ adim ≤ kabaKuvvetSayisi eleman adim := by
  induction adim with
  | zero => intro eleman _; simp [kabaKuvvetSayisi]
  | succ adim ilerle =>
      intro eleman bir
      unfold kabaKuvvetSayisi
      have ic := ilerle (eleman + 1) (by omega)
      have carpan : 4 ≤ 4 * eleman * eleman := by
        have : 1 ≤ eleman * eleman := Nat.mul_le_mul bir bir
        rw [Nat.mul_assoc]; omega
      rw [Nat.pow_succ]
      calc 4 ^ adim * 4 ≤ kabaKuvvetSayisi (eleman + 1) adim * (4 * eleman * eleman) :=
            Nat.mul_le_mul ic carpan
        _ = 4 * eleman * eleman * kabaKuvvetSayisi (eleman + 1) adim := Nat.mul_comm _ _

def birlestirmeAdimlari : Nat → Nat → List Nat → List Nat → Option (List (Islem × Nat × Nat))
  | 0, _, pozitifler, eksiler => if pozitifler = [] ∧ eksiler = [] then some [] else none
  | yakit + 1, ara, pozitifler, [] =>
      match pozitifler with
      | [] => some []
      | artı :: pozitifKalan =>
          (birlestirmeAdimlari yakit (ara + artı) pozitifKalan []).map (fun alt => (Islem.topla, ara, artı) :: alt)
  | yakit + 1, ara, pozitifler, eksi :: eksiKalan =>
      if eksi < ara then
        (birlestirmeAdimlari yakit (ara - eksi) pozitifler eksiKalan).map (fun alt => (Islem.cikar, ara, eksi) :: alt)
      else
        match pozitifler with
        | [] => none
        | artı :: pozitifKalan =>
            (birlestirmeAdimlari yakit (ara + artı) pozitifKalan (eksi :: eksiKalan)).map
              (fun alt => (Islem.topla, ara, artı) :: alt)

theorem birlestirme_adimlari_saglam (sinir : Nat) (yakit : Nat) :
    ∀ (ara : Nat) (pozitifler eksiler liste : List Nat),
      0 < ara → ara ∈ liste →
      (∀ eleman, eleman ∈ pozitifler → 0 < eleman ∧ eleman ∈ liste) →
      (∀ eleman, eleman ∈ eksiler → 0 < eleman ∧ eleman ∈ liste) →
      eksiler.sum < ara + pozitifler.sum → ara + pozitifler.sum ≤ sinir →
      pozitifler.length + eksiler.length ≤ yakit →
      ∃ adimlar son, birlestirmeAdimlari yakit ara pozitifler eksiler = some adimlar ∧
        adimlar.length = pozitifler.length + eksiler.length ∧
        degerProgramiKos sinir adimlar liste = some son ∧ (ara + pozitifler.sum - eksiler.sum) ∈ son := by
  induction yakit with
  | zero =>
      intro ara pozitifler eksiler liste _ araUye _ _ _ _ uzunluk
      have p : pozitifler = [] := List.eq_nil_of_length_eq_zero (by omega)
      have e : eksiler = [] := List.eq_nil_of_length_eq_zero (by omega)
      subst p; subst e
      exact ⟨[], liste, by simp [birlestirmeAdimlari], rfl, by simp [degerProgramiKos], by simpa using araUye⟩
  | succ onceki ilerle =>
      intro ara pozitifler eksiler liste araPozitif araUye pozitifTum eksiTum toplamSart ustSart uzunluk
      cases eksiler with
      | nil =>
          cases pozitifler with
          | nil =>
              exact ⟨[], liste, by simp [birlestirmeAdimlari], rfl, by simp [degerProgramiKos], by simpa using araUye⟩
          | cons artı pozitifKalan =>
              obtain ⟨artıPozitif, artıUye⟩ := pozitifTum artı (List.mem_cons_self ..)
              simp only [List.sum_cons, List.sum_nil, List.length_cons, List.length_nil] at toplamSart ustSart uzunluk
              have sonucVar : islemSonucu sinir Islem.topla ara artı = some (ara + artı) := by
                exact (islemSonucu_kaide_uc sinir Islem.topla ara artı (ara + artı)).mpr
                  ⟨by omega, by omega, rfl, by omega⟩
              have yeniUye : ∀ eleman, eleman ∈ liste → eleman ∈ liste ++ [ara + artı] :=
                fun eleman uye => List.mem_append.mpr (Or.inl uye)
              obtain ⟨adimlar, son, bulundu, uzun, kosu, deger⟩ := ilerle (ara + artı) pozitifKalan [] (liste ++ [ara + artı])
                (by omega) (List.mem_append.mpr (Or.inr (by simp)))
                (fun eleman uye => by
                  obtain ⟨a, b⟩ := pozitifTum eleman (List.mem_cons_of_mem _ uye)
                  exact ⟨a, yeniUye _ b⟩)
                (fun eleman uye => by cases uye)
                (by simp only [List.sum_nil]; omega) (by omega) (by simp; omega)
              refine ⟨(Islem.topla, ara, artı) :: adimlar, son, ?_, ?_, ?_, ?_⟩
              · simp only [birlestirmeAdimlari, bulundu, Option.map_some]
              · simp [uzun]
              · unfold degerProgramiKos
                rw [if_pos ⟨araUye, artıUye⟩, sonucVar]
                exact kosu
              · simp only [List.sum_cons, List.sum_nil]
                have : ara + (artı + pozitifKalan.sum) - 0 = ara + artı + pozitifKalan.sum - 0 := by omega
                rw [this]; exact deger
      | cons eksi eksiKalan =>
          obtain ⟨eksiPozitif, eksiUye⟩ := eksiTum eksi (List.mem_cons_self ..)
          by_cases kucuk : eksi < ara
          · simp only [List.sum_cons, List.length_cons] at toplamSart uzunluk
            have sonucVar : islemSonucu sinir Islem.cikar ara eksi = some (ara - eksi) := by
              have : ara ≤ ara + pozitifler.sum := Nat.le_add_right _ _
              exact (islemSonucu_kaide_uc sinir Islem.cikar ara eksi (ara - eksi)).mpr
                ⟨by omega, by omega, rfl, kucuk⟩
            have yeniUye : ∀ eleman, eleman ∈ liste → eleman ∈ liste ++ [ara - eksi] :=
              fun eleman uye => List.mem_append.mpr (Or.inl uye)
            obtain ⟨adimlar, son, bulundu, uzun, kosu, deger⟩ := ilerle (ara - eksi) pozitifler eksiKalan
              (liste ++ [ara - eksi]) (by omega) (List.mem_append.mpr (Or.inr (by simp)))
              (fun eleman uye => by
                obtain ⟨a, b⟩ := pozitifTum eleman uye
                exact ⟨a, yeniUye _ b⟩)
              (fun eleman uye => by
                obtain ⟨a, b⟩ := eksiTum eleman (List.mem_cons_of_mem _ uye)
                exact ⟨a, yeniUye _ b⟩)
              (by omega) (by omega) (by omega)
            refine ⟨(Islem.cikar, ara, eksi) :: adimlar, son, ?_, ?_, ?_, ?_⟩
            · simp only [birlestirmeAdimlari, if_pos kucuk, bulundu, Option.map_some]
            · simp [uzun]; omega
            · unfold degerProgramiKos
              rw [if_pos ⟨araUye, eksiUye⟩, sonucVar]
              exact kosu
            · simp only [List.sum_cons]
              have : ara + pozitifler.sum - (eksi + eksiKalan.sum) = ara - eksi + pozitifler.sum - eksiKalan.sum := by omega
              rw [this]; exact deger
          · cases pozitifler with
            | nil =>
                exfalso
                simp only [List.sum_cons, List.sum_nil] at toplamSart
                omega
            | cons artı pozitifKalan =>
                obtain ⟨artıPozitif, artıUye⟩ := pozitifTum artı (List.mem_cons_self ..)
                simp only [List.sum_cons, List.length_cons] at toplamSart ustSart uzunluk
                have sonucVar : islemSonucu sinir Islem.topla ara artı = some (ara + artı) := by
                  exact (islemSonucu_kaide_uc sinir Islem.topla ara artı (ara + artı)).mpr
                    ⟨by omega, by omega, rfl, by omega⟩
                have yeniUye : ∀ eleman, eleman ∈ liste → eleman ∈ liste ++ [ara + artı] :=
                  fun eleman uye => List.mem_append.mpr (Or.inl uye)
                obtain ⟨adimlar, son, bulundu, uzun, kosu, deger⟩ := ilerle (ara + artı) pozitifKalan (eksi :: eksiKalan)
                  (liste ++ [ara + artı]) (by omega) (List.mem_append.mpr (Or.inr (by simp)))
                  (fun eleman uye => by
                    obtain ⟨a, b⟩ := pozitifTum eleman (List.mem_cons_of_mem _ uye)
                    exact ⟨a, yeniUye _ b⟩)
                  (fun eleman uye => by
                    obtain ⟨a, b⟩ := eksiTum eleman uye
                    exact ⟨a, yeniUye _ b⟩)
                  (by simp only [List.sum_cons]; omega) (by omega) (by simp only [List.length_cons]; omega)
                refine ⟨(Islem.topla, ara, artı) :: adimlar, son, ?_, ?_, ?_, ?_⟩
                · simp only [birlestirmeAdimlari, if_neg kucuk, bulundu, Option.map_some]
                · simp [uzun]; omega
                · unfold degerProgramiKos
                  rw [if_pos ⟨araUye, artıUye⟩, sonucVar]
                  exact kosu
                · simp only [List.sum_cons] at deger ⊢
                  have : ara + (artı + pozitifKalan.sum) - (eksi + eksiKalan.sum) =
                      ara + artı + pozitifKalan.sum - (eksi + eksiKalan.sum) := by omega
                  rw [this]; exact deger


def pozitifDegerler (deger : Nat → Nat) (satir : List Terim) : List Nat :=
  (satir.filter (fun terim => decide (terim.2 = 1))).map (fun terim => deger terim.1)

def eksiDegerler (deger : Nat → Nat) (satir : List Terim) : List Nat :=
  (satir.filter (fun terim => decide (terim.2 = -1))).map (fun terim => deger terim.1)

theorem satir_degeri_iki_kume (deger : Nat → Nat) (satir : List Terim)
    (isaretli : ∀ terim, terim ∈ satir → terim.2 = 1 ∨ terim.2 = -1) :
    satirDegeri (fun sutun => (deger sutun : Int)) satir =
      ((pozitifDegerler deger satir).sum : Int) - ((eksiDegerler deger satir).sum : Int) := by
  induction satir with
  | nil => simp [satirDegeri, pozitifDegerler, eksiDegerler]
  | cons bas kalan ilerle =>
      have ilkIsaret := isaretli bas (List.mem_cons_self ..)
      have kalanEsit := ilerle (fun terim uye => isaretli terim (List.mem_cons_of_mem _ uye))
      have ayrik : satirDegeri (fun sutun => (deger sutun : Int)) (bas :: kalan) =
          bas.2 * (deger bas.1 : Int) + satirDegeri (fun sutun => (deger sutun : Int)) kalan := by
        simp [satirDegeri]
      rw [ayrik, kalanEsit]
      rcases ilkIsaret with bir | eksiBir
      · simp only [pozitifDegerler, eksiDegerler, List.filter_cons, bir, decide_true, ite_true,
          List.map_cons, List.sum_cons] at *
        simp
        omega
      · simp only [pozitifDegerler, eksiDegerler, List.filter_cons, eksiBir] at *
        simp
        omega

theorem satir_hedefi_ulasilir (sinir : Nat) (deger : Nat → Nat) (satir : List Terim)
    (isaretli : ∀ terim, terim ∈ satir → terim.2 = 1 ∨ terim.2 = -1)
    (liste : List Nat) (ara : Nat) (pozitifKalan : List Nat)
    (kume : pozitifDegerler deger satir = ara :: pozitifKalan)
    (araUye : ara ∈ liste) (araPozitif : 0 < ara)
    (pozitifTum : ∀ eleman, eleman ∈ pozitifKalan → 0 < eleman ∧ eleman ∈ liste)
    (eksiTum : ∀ eleman, eleman ∈ eksiDegerler deger satir → 0 < eleman ∧ eleman ∈ liste)
    (hedef : Nat) (hedefDegeri : (hedef : Int) = satirDegeri (fun sutun => (deger sutun : Int)) satir)
    (hedefPozitif : 0 < hedef) (ustSinir : ara + pozitifKalan.sum ≤ sinir) :
    ∃ adimlar son, adimlar.length = pozitifKalan.length + (eksiDegerler deger satir).length ∧
      degerProgramiKos sinir adimlar liste = some son ∧ hedef ∈ son := by
  have iki := satir_degeri_iki_kume deger satir isaretli
  rw [kume] at iki
  simp only [List.sum_cons] at iki
  have toplamSart : (eksiDegerler deger satir).sum < ara + pozitifKalan.sum := by omega
  obtain ⟨adimlar, son, _, uzun, kosu, uye⟩ := birlestirme_adimlari_saglam sinir
    (pozitifKalan.length + (eksiDegerler deger satir).length) ara pozitifKalan (eksiDegerler deger satir) liste
    araPozitif araUye pozitifTum eksiTum toplamSart ustSinir (Nat.le_refl _)
  have esit : hedef = ara + pozitifKalan.sum - (eksiDegerler deger satir).sum := by omega
  exact ⟨adimlar, son, uzun, kosu, by rw [esit]; exact uye⟩



theorem iki_kumenin_uzunlugu (deger : Nat → Nat) (satir : List Terim)
    (isaretli : ∀ terim, terim ∈ satir → terim.2 = 1 ∨ terim.2 = -1) :
    (pozitifDegerler deger satir).length + (eksiDegerler deger satir).length = satir.length := by
  induction satir with
  | nil => simp [pozitifDegerler, eksiDegerler]
  | cons bas kalan ilerle =>
      have ilkIsaret := isaretli bas (List.mem_cons_self ..)
      have kalanEsit := ilerle (fun terim uye => isaretli terim (List.mem_cons_of_mem _ uye))
      rcases ilkIsaret with bir | eksiBir
      · simp only [pozitifDegerler, eksiDegerler, List.filter_cons, bir, List.length_map] at *
        simp
        omega
      · simp only [pozitifDegerler, eksiDegerler, List.filter_cons, eksiBir, List.length_map] at *
        simp
        omega

def SatirKosulu (sinir : Nat) (deger : Nat → Nat) (liste : List Nat) (satir : List Terim) (hedef : Nat) : Prop :=
  (∀ terim, terim ∈ satir → terim.2 = 1 ∨ terim.2 = -1) ∧
  (∃ ara pozitifKalan, pozitifDegerler deger satir = ara :: pozitifKalan ∧ ara ∈ liste ∧ 0 < ara ∧
    (∀ eleman, eleman ∈ pozitifKalan → 0 < eleman ∧ eleman ∈ liste) ∧
    ara + pozitifKalan.sum ≤ sinir) ∧
  (∀ eleman, eleman ∈ eksiDegerler deger satir → 0 < eleman ∧ eleman ∈ liste) ∧
  (hedef : Int) = satirDegeri (fun sutun => (deger sutun : Int)) satir ∧ 0 < hedef

theorem satir_ulasilir (sinir : Nat) (deger : Nat → Nat) (liste : List Nat) (satir : List Terim) (hedef : Nat)
    (kosul : SatirKosulu sinir deger liste satir hedef) :
    Ulasilir sinir [hedef] (satirMaliyeti satir) liste := by
  obtain ⟨isaretli, ⟨ara, pozitifKalan, kume, araUye, araPozitif, pozitifTum, ust⟩, eksiTum, hedefDegeri, hedefPozitif⟩ := kosul
  obtain ⟨adimlar, son, uzun, kosu, uye⟩ := satir_hedefi_ulasilir sinir deger satir isaretli liste ara pozitifKalan
    kume araUye araPozitif pozitifTum eksiTum hedef hedefDegeri hedefPozitif ust
  have uzunluk := iki_kumenin_uzunlugu deger satir isaretli
  rw [kume] at uzunluk
  simp only [List.length_cons] at uzunluk
  have esit : adimlar.length = satirMaliyeti satir := by
    unfold satirMaliyeti
    omega
  rw [← esit]
  exact deger_programi_ulasilir sinir [hedef] adimlar liste son kosu
    ((hedefTamam_iff _ _).mpr (fun istenen u => by
      have : istenen = hedef := by simpa using u
      rw [this]; exact uye))

theorem rbod_cozucusu_saglam (sinir : Nat) (deger : Nat → Nat) (liste : List Nat) :
    ∀ (satirlar : List (List Terim × Nat)),
      (∀ cift, cift ∈ satirlar → SatirKosulu sinir deger liste cift.1 cift.2) →
      Ulasilir sinir (satirlar.map (fun cift => cift.2)) (satirlar.map (fun cift => satirMaliyeti cift.1)).sum liste := by
  intro satirlar
  induction satirlar with
  | nil =>
      intro _
      exact Ulasilir.tamam _ _ ((hedefTamam_iff _ _).mp (by simp [hedefTamam]))
  | cons bas kalan ilerle =>
      intro hepsi
      have ilk := satir_ulasilir sinir deger liste bas.1 bas.2 (hepsi bas (List.mem_cons_self ..))
      have geri := ilerle (fun cift uye => hepsi cift (List.mem_cons_of_mem _ uye))
      have birlesim := program_ulasilirlik_birlesimi sinir [bas.2] _ liste _ _ ilk geri
      simpa using birlesim


theorem program_listede_buyur (sinir : Nat) :
    ∀ (adimlar : List (Islem × Nat × Nat)) (liste buyuk son : List Nat),
      degerProgramiKos sinir adimlar liste = some son → (∀ x, x ∈ liste → x ∈ buyuk) →
      ∃ buyukSon, degerProgramiKos sinir adimlar buyuk = some buyukSon ∧ ∀ x, x ∈ son → x ∈ buyukSon := by
  intro adimlar
  induction adimlar with
  | nil =>
      intro liste buyuk son kosu altKume
      simp only [degerProgramiKos, Option.some.injEq] at kosu
      subst kosu
      exact ⟨buyuk, rfl, altKume⟩
  | cons adim kalan ilerle =>
      intro liste buyuk son kosu altKume
      obtain ⟨islem, birinci, ikinci⟩ := adim
      unfold degerProgramiKos at kosu
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · rw [if_pos uyeler] at kosu
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp [hesap] at kosu
        | some sonuc =>
            simp only [hesap] at kosu
            have yeniKume : ∀ x, x ∈ liste ++ [sonuc] → x ∈ buyuk ++ [sonuc] := by
              intro x uye
              rcases List.mem_append.mp uye with eski | yeni
              · exact List.mem_append.mpr (Or.inl (altKume x eski))
              · exact List.mem_append.mpr (Or.inr yeni)
            obtain ⟨buyukSon, buyukKosu, buyukKume⟩ := ilerle _ (buyuk ++ [sonuc]) son kosu yeniKume
            refine ⟨buyukSon, ?_, buyukKume⟩
            unfold degerProgramiKos
            rw [if_pos ⟨altKume _ uyeler.1, altKume _ uyeler.2⟩, hesap]
            exact buyukKosu
      · rw [if_neg uyeler] at kosu
        cases kosu

theorem deger_programi_birles (sinir : Nat) :
    ∀ (ilk son : List (Islem × Nat × Nat)) (liste : List Nat),
      degerProgramiKos sinir (ilk ++ son) liste =
        match degerProgramiKos sinir ilk liste with
        | some ara => degerProgramiKos sinir son ara
        | none => none := by
  intro ilk
  induction ilk with
  | nil => intro son liste; simp [degerProgramiKos]
  | cons adim kalan ilerle =>
      intro son liste
      obtain ⟨islem, birinci, ikinci⟩ := adim
      simp only [List.cons_append, degerProgramiKos]
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · simp only [if_pos uyeler]
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp
        | some sonuc => simp only []; exact ilerle son _
      · simp only [if_neg uyeler]

theorem pencere_yeniden_yazimi (sinir : Nat) (onek eski yeni sonek : List (Islem × Nat × Nat))
    (liste : List Nat) (hedef : List Nat) (sonListe : List Nat)
    (kosu : degerProgramiKos sinir (onek ++ eski ++ sonek) liste = some sonListe)
    (hedefTamamMi : hedefTamam hedef sonListe = true)
    (ortakGiris : ∀ ara, degerProgramiKos sinir onek liste = some ara →
      ∀ eskiSon, degerProgramiKos sinir eski ara = some eskiSon →
        ∃ yeniSon, degerProgramiKos sinir yeni ara = some yeniSon ∧ ∀ x, x ∈ eskiSon → x ∈ yeniSon) :
    ∃ yeniSonListe, degerProgramiKos sinir (onek ++ yeni ++ sonek) liste = some yeniSonListe ∧
      hedefTamam hedef yeniSonListe = true ∧
      (onek ++ yeni ++ sonek).length + eski.length = (onek ++ eski ++ sonek).length + yeni.length := by
  rw [List.append_assoc, deger_programi_birles] at kosu
  cases birinci : degerProgramiKos sinir onek liste with
  | none => rw [birinci] at kosu; simp at kosu
  | some ara =>
      rw [birinci] at kosu
      simp only [] at kosu
      rw [deger_programi_birles] at kosu
      cases ikinci : degerProgramiKos sinir eski ara with
      | none => rw [ikinci] at kosu; simp at kosu
      | some eskiSon =>
          rw [ikinci] at kosu
          simp only [] at kosu
          obtain ⟨yeniSon, yeniKosu, yeniKume⟩ := ortakGiris ara birinci eskiSon ikinci
          obtain ⟨buyukSon, buyukKosu, buyukKume⟩ := program_listede_buyur sinir sonek eskiSon yeniSon sonListe kosu yeniKume
          refine ⟨buyukSon, ?_, hedef_tamam_buyuk_listede hedef sonListe buyukSon hedefTamamMi buyukKume, ?_⟩
          · rw [List.append_assoc, deger_programi_birles, birinci]
            simp only []
            rw [deger_programi_birles, yeniKosu]
            exact buyukKosu
          · simp only [List.length_append]; omega


def HavuzCozumu (sinir : Nat) (havuz : List (Islem × Nat × Nat)) (liste hedef : List Nat) (uzunluk : Nat) : Prop :=
  ∃ adimlar son, adimlar.length = uzunluk ∧ (∀ adim, adim ∈ adimlar → adim ∈ havuz) ∧
    degerProgramiKos sinir adimlar liste = some son ∧ hedefTamam hedef son = true

theorem havuz_buyudukce_cozum_korunur (sinir : Nat) (havuz buyukHavuz : List (Islem × Nat × Nat))
    (liste hedef : List Nat) (uzunluk : Nat) (altKume : ∀ adim, adim ∈ havuz → adim ∈ buyukHavuz)
    (cozum : HavuzCozumu sinir havuz liste hedef uzunluk) : HavuzCozumu sinir buyukHavuz liste hedef uzunluk := by
  obtain ⟨adimlar, son, uzun, uye, kosu, tamam⟩ := cozum
  exact ⟨adimlar, son, uzun, fun adim a => altKume _ (uye adim a), kosu, tamam⟩

theorem aday_havuzda_kotu_degil (sinir : Nat) (adaylar : List (List (Islem × Nat × Nat)))
    (liste hedef : List Nat) (aday : List (Islem × Nat × Nat)) (adayVar : aday ∈ adaylar)
    (adayGecerli : ∃ son, degerProgramiKos sinir aday liste = some son ∧ hedefTamam hedef son = true) :
    HavuzCozumu sinir adaylar.flatten liste hedef aday.length := by
  obtain ⟨son, kosu, tamam⟩ := adayGecerli
  exact ⟨aday, son, rfl, fun adim a => List.mem_flatten.mpr ⟨aday, adayVar, a⟩, kosu, tamam⟩

def sonKullanimSirasi (ag : UretimAginiTarifi) (dugum : Nat) : Nat :=
  ((List.range ag.uretimSayisi).filter (fun komut =>
    decide (ag.birinciAta (ag.baslangicSayisi + komut) = dugum) ||
      decide (ag.ikinciAta (ag.baslangicSayisi + komut) = dugum))).foldr (fun komut en => max (komut + 1) en) 0

theorem foldr_en_buyuk_kucuk (liste : List Nat) (x : Nat) :
    x < liste.foldr (fun komut en => max (komut + 1) en) 0 ↔ ∃ komut, komut ∈ liste ∧ x ≤ komut := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.foldr_cons, List.mem_cons]
      constructor
      · intro h
        by_cases birinci : x < bas + 1
        · exact ⟨bas, Or.inl rfl, by omega⟩
        · have : x < kalan.foldr (fun komut en => max (komut + 1) en) 0 := by
            have := Nat.max_def (n := bas + 1) (m := kalan.foldr (fun komut en => max (komut + 1) en) 0)
            split at this <;> omega
          obtain ⟨k, uye, sart⟩ := ilerle.mp this
          exact ⟨k, Or.inr uye, sart⟩
      · rintro ⟨k, uye, sart⟩
        rcases uye with esit | uye
        · subst esit
          have := Nat.le_max_left (k + 1) (kalan.foldr (fun komut en => max (komut + 1) en) 0)
          omega
        · have := ilerle.mpr ⟨k, uye, sart⟩
          have := Nat.le_max_right (bas + 1) (kalan.foldr (fun komut en => max (komut + 1) en) 0)
          omega

theorem canlilik_araligi (ag : UretimAginiTarifi) (dogum son dugum : Nat) :
    dugum ∈ YukluDugumler ag dogum son ↔ dugum < dogum ∧ son < sonKullanimSirasi ag dugum := by
  rw [yuklu_dugum_iff]
  apply and_congr_right
  intro _
  unfold sonKullanimSirasi
  rw [foldr_en_buyuk_kucuk, sonradan_kullanilir_iff]
  constructor
  · rintro ⟨komut, kisa, sonSart, ata⟩
    refine ⟨komut, List.mem_filter.mpr ⟨List.mem_range.mpr kisa, ?_⟩, sonSart⟩
    simp only [Bool.or_eq_true, decide_eq_true_eq]
    exact ata
  · rintro ⟨komut, uye, sonSart⟩
    obtain ⟨kisa, ata⟩ := List.mem_filter.mp uye
    simp only [Bool.or_eq_true, decide_eq_true_eq] at ata
    exact ⟨komut, List.mem_range.mp kisa, sonSart, ata⟩


def AsalMi (asal : Nat) : Prop := 2 ≤ asal ∧ ∀ bolen, bolen ∣ asal → bolen = 1 ∨ bolen = asal

theorem asal_carpimi_boler (asal birinci ikinci : Nat) (asalMi : AsalMi asal)
    (boler : asal ∣ birinci * ikinci) : asal ∣ birinci ∨ asal ∣ ikinci := by
  by_cases birinciBoler : asal ∣ birinci
  · exact Or.inl birinciBoler
  · right
    have ortak : Nat.gcd asal birinci = 1 := by
      rcases asalMi.2 _ (Nat.gcd_dvd_left asal birinci) with bir | asalEsit
      · exact bir
      · exfalso
        apply birinciBoler
        have := Nat.gcd_dvd_right asal birinci
        rw [asalEsit] at this
        exact this
    exact Nat.Coprime.dvd_of_dvd_mul_left ortak boler

def UsDegeri (asal sayi us : Nat) : Prop := asal ^ us ∣ sayi ∧ ¬ asal ^ (us + 1) ∣ sayi

theorem us_degeri_tektir (asal sayi birinci ikinci : Nat) (asalMi : AsalMi asal) (sayiPozitif : 0 < sayi)
    (bir : UsDegeri asal sayi birinci) (iki : UsDegeri asal sayi ikinci) : birinci = ikinci := by
  have yeterli : ∀ kucuk buyuk, UsDegeri asal sayi kucuk → UsDegeri asal sayi buyuk → ¬ kucuk < buyuk := by
    intro kucuk buyuk ilk son kisa
    apply ilk.2
    have kuvvet : asal ^ (kucuk + 1) ∣ asal ^ buyuk := Nat.pow_dvd_pow asal kisa
    exact Nat.dvd_trans kuvvet son.1
  by_cases a : birinci < ikinci
  · exact absurd a (yeterli _ _ bir iki)
  · by_cases b : ikinci < birinci
    · exact absurd b (yeterli _ _ iki bir)
    · omega

theorem us_degeri_var (asal : Nat) (asalMi : AsalMi asal) :
    ∀ sayi, 0 < sayi → ∃ us, UsDegeri asal sayi us := by
  intro sayi
  induction sayi using Nat.strongRecOn with
  | _ sayi ilerle =>
      intro pozitif
      by_cases boler : asal ∣ sayi
      · obtain ⟨bolum, esit⟩ := boler
        have bolumPozitif : 0 < bolum := by
          rcases Nat.eq_zero_or_pos bolum with sifir | p
          · rw [sifir] at esit; omega
          · exact p
        have kucuk : bolum < sayi := by
          have := asalMi.1
          rw [esit]
          calc bolum = 1 * bolum := (Nat.one_mul _).symm
            _ < asal * bolum := Nat.mul_lt_mul_of_pos_right (by omega) bolumPozitif
        obtain ⟨us, usBolunur, usBolunmez⟩ := ilerle bolum kucuk bolumPozitif
        refine ⟨us + 1, ?_, ?_⟩
        · rw [esit, Nat.pow_succ, Nat.mul_comm (asal ^ us) asal]
          exact Nat.mul_dvd_mul_left asal usBolunur
        · intro yanlis
          apply usBolunmez
          have ps : asal ^ (us + 1 + 1) = asal ^ (us + 1) * asal := Nat.pow_succ _ _
          rw [esit, ps] at yanlis
          have bos : asal * asal ^ (us + 1) ∣ asal * bolum := by
            rw [Nat.mul_comm asal (asal ^ (us + 1))]; exact yanlis
          exact Nat.dvd_of_mul_dvd_mul_left (by have := asalMi.1; omega) bos
      · refine ⟨0, by simp, ?_⟩
        simpa using boler

theorem carpma_us_toplamidir (asal birinci ikinci birinciUs ikinciUs : Nat) (asalMi : AsalMi asal)
    (birinciPozitif : 0 < birinci) (ikinciPozitif : 0 < ikinci)
    (bir : UsDegeri asal birinci birinciUs) (iki : UsDegeri asal ikinci ikinciUs) :
    UsDegeri asal (birinci * ikinci) (birinciUs + ikinciUs) := by
  obtain ⟨birinciKalan, birinciEsit⟩ := bir.1
  obtain ⟨ikinciKalan, ikinciEsit⟩ := iki.1
  have asalPozitif : 0 < asal := by have := asalMi.1; omega
  have birinciKalanBolunmez : ¬ asal ∣ birinciKalan := by
    intro boler
    apply bir.2
    obtain ⟨k, ke⟩ := boler
    exact ⟨k, by rw [birinciEsit, ke, Nat.pow_succ, Nat.mul_assoc]⟩
  have ikinciKalanBolunmez : ¬ asal ∣ ikinciKalan := by
    intro boler
    apply iki.2
    obtain ⟨k, ke⟩ := boler
    exact ⟨k, by rw [ikinciEsit, ke, Nat.pow_succ, Nat.mul_assoc]⟩
  have toplamEsit : birinci * ikinci = asal ^ (birinciUs + ikinciUs) * (birinciKalan * ikinciKalan) := by
    rw [birinciEsit, ikinciEsit, Nat.pow_add]
    calc asal ^ birinciUs * birinciKalan * (asal ^ ikinciUs * ikinciKalan)
        = asal ^ birinciUs * (birinciKalan * (asal ^ ikinciUs * ikinciKalan)) := Nat.mul_assoc _ _ _
      _ = asal ^ birinciUs * (asal ^ ikinciUs * (birinciKalan * ikinciKalan)) := by
          rw [← Nat.mul_assoc birinciKalan, Nat.mul_comm birinciKalan (asal ^ ikinciUs), Nat.mul_assoc]
      _ = asal ^ birinciUs * asal ^ ikinciUs * (birinciKalan * ikinciKalan) := (Nat.mul_assoc _ _ _).symm
  refine ⟨⟨birinciKalan * ikinciKalan, toplamEsit⟩, ?_⟩
  intro yanlis
  rw [toplamEsit, Nat.pow_succ] at yanlis
  have kuvvetPozitif : 0 < asal ^ (birinciUs + ikinciUs) := Nat.pow_pos asalPozitif
  have son : asal ∣ birinciKalan * ikinciKalan := Nat.dvd_of_mul_dvd_mul_left kuvvetPozitif yanlis
  rcases asal_carpimi_boler _ _ _ asalMi son with a | b
  · exact birinciKalanBolunmez a
  · exact ikinciKalanBolunmez b


theorem bolme_us_farkidir (asal bolunen bolen bolum bolenUs bolumUs bolunenUs : Nat) (asalMi : AsalMi asal)
    (bolenPozitif : 0 < bolen) (bolumPozitif : 0 < bolum) (esit : bolunen = bolen * bolum)
    (bolenDegeri : UsDegeri asal bolen bolenUs) (bolumDegeri : UsDegeri asal bolum bolumUs)
    (bolunenDegeri : UsDegeri asal bolunen bolunenUs) : bolunenUs = bolenUs + bolumUs := by
  have carpim := carpma_us_toplamidir asal bolen bolum bolenUs bolumUs asalMi bolenPozitif bolumPozitif bolenDegeri bolumDegeri
  rw [← esit] at carpim
  have pozitif : 0 < bolunen := by rw [esit]; exact Nat.mul_pos bolenPozitif bolumPozitif
  exact us_degeri_tektir asal bolunen _ _ asalMi pozitif bolunenDegeri carpim

def nokta (katsayilar degerler : List Int) : Int :=
  (List.zipWith (fun katsayi deger => katsayi * deger) katsayilar degerler).sum

theorem nokta_toplami : ∀ (birinci ikinci degerler : List Int), birinci.length = ikinci.length →
    nokta (List.zipWith (· + ·) birinci ikinci) degerler = nokta birinci degerler + nokta ikinci degerler := by
  intro birinci
  induction birinci with
  | nil =>
      intro ikinci degerler uzunluk
      have bos : ikinci = [] := List.eq_nil_of_length_eq_zero (by simpa using uzunluk.symm)
      subst bos
      simp [nokta]
  | cons bas kalan ilerle =>
      intro ikinci degerler uzunluk
      cases ikinci with
      | nil => simp at uzunluk
      | cons ikinciBas ikinciKalan =>
          cases degerler with
          | nil => simp [nokta]
          | cons deger degerKalan =>
              have kalanUzunluk : kalan.length = ikinciKalan.length := by simpa using uzunluk
              have son := ilerle ikinciKalan degerKalan kalanUzunluk
              unfold nokta at son ⊢
              simp only [List.zipWith_cons_cons, List.sum_cons]
              rw [son, Int.add_mul]
              omega

theorem nokta_kati : ∀ (katsayilar degerler : List Int) (kat : Int),
    nokta (katsayilar.map (fun katsayi => kat * katsayi)) degerler = kat * nokta katsayilar degerler := by
  intro katsayilar
  induction katsayilar with
  | nil => intro degerler kat; simp [nokta]
  | cons bas kalan ilerle =>
      intro degerler kat
      cases degerler with
      | nil => simp [nokta]
      | cons deger degerKalan =>
          have son := ilerle degerKalan kat
          unfold nokta at son ⊢
          simp only [List.map_cons, List.zipWith_cons_cons, List.sum_cons]
          rw [son, Int.mul_add, Int.mul_assoc]

def Iliski (katsayilar degerler : List Int) : Prop := nokta katsayilar degerler = 0

theorem iliski_toplami (birinci ikinci degerler : List Int) (bir : Iliski birinci degerler)
    (iki : Iliski ikinci degerler) (uzunluk : birinci.length = ikinci.length) :
    Iliski (List.zipWith (· + ·) birinci ikinci) degerler := by
  unfold Iliski at *
  rw [nokta_toplami _ _ _ uzunluk, bir, iki]
  rfl

theorem iliski_kati (katsayilar degerler : List Int) (kat : Int) (bir : Iliski katsayilar degerler) :
    Iliski (katsayilar.map (fun katsayi => kat * katsayi)) degerler := by
  unfold Iliski at *
  rw [nokta_kati, bir]
  exact Int.mul_zero _

theorem iliskiden_hedef_cikarimi (deger : Int) (kalanKatsayilar : List Int) (kalanDegerler : List Int)
    (bagil : Iliski (1 :: kalanKatsayilar) (deger :: kalanDegerler)) :
    deger = -(nokta kalanKatsayilar kalanDegerler) := by
  unfold Iliski nokta at bagil
  unfold nokta
  simp only [List.zipWith_cons_cons, List.sum_cons] at bagil
  omega

def yukselt (birinci ikinci : Int) : List Int :=
  [1, birinci, ikinci, birinci * birinci, birinci * ikinci, ikinci * ikinci]

def dogrusalUygula (matris : List (List Int)) (vektor : List Int) : List Int :=
  matris.map (fun satir => (List.zipWith (fun katsayi eleman => katsayi * eleman) satir vektor).sum)

def toplamaMatrisi : List (List Int) :=
  [[1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0],
   [0, 0, 0, 1, 2, 1], [0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 1]]

theorem toplama_yukseltilmis_dogrusaldir (birinci ikinci : Int) :
    dogrusalUygula toplamaMatrisi (yukselt birinci ikinci) = yukselt (birinci + ikinci) ikinci := by
  simp only [dogrusalUygula, toplamaMatrisi, yukselt, List.map_cons, List.map_nil, List.zipWith_cons_cons,
    List.zipWith_nil_left, List.sum_cons, List.sum_nil]
  have a : (birinci + ikinci) * (birinci + ikinci) = birinci * birinci + 2 * (birinci * ikinci) + ikinci * ikinci := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm ikinci birinci]; omega
  have b : (birinci + ikinci) * ikinci = birinci * ikinci + ikinci * ikinci := Int.add_mul _ _ _
  simp only [a, b, List.cons.injEq, and_true]
  omega

theorem carpim_yukseltilmiste_koordinattir (birinci ikinci : Int) :
    (yukselt birinci ikinci)[4]? = some (birinci * ikinci) := by
  rfl

def olcekBolmesi (sinir olcekli olcek hedef : Nat) : Prop :=
  0 < olcek ∧ olcekli = olcek * hedef ∧ 1 ≤ hedef ∧ hedef ≤ sinir

theorem olcek_bolmesi_kalansizdir (sinir olcekli olcek hedef : Nat) (olcekSart : olcekBolmesi sinir olcekli olcek hedef) :
    islemSonucu sinir Islem.bol olcekli olcek = some hedef := by
  obtain ⟨pozitif, esit, alt, ust⟩ := olcekSart
  apply (islemSonucu_kaide_uc sinir Islem.bol olcekli olcek hedef).mpr
  exact ⟨alt, ust, by rw [esit, Nat.mul_comm], pozitif⟩



def aralikPolinomu (sinir : Nat) (sayi : Int) : Int :=
  carpimListesi ((List.range sinir).map (fun (sira : Nat) => sayi - ((sira : Int) + 1)))

theorem aralik_polinomu_sifir_iff (sinir : Nat) (sayi : Int) :
    aralikPolinomu sinir sayi = 0 ↔ 1 ≤ sayi ∧ sayi ≤ sinir := by
  unfold aralikPolinomu
  constructor
  · intro sifir
    have uye := carpim_listesi_sifir_ters _ sifir
    obtain ⟨sira, kucuk, esit⟩ := List.mem_map.mp uye
    have kisa := List.mem_range.mp kucuk
    omega
  · rintro ⟨alt, ust⟩
    apply carpim_listesi_sifir
    apply List.mem_map.mpr
    refine ⟨(sayi - 1).toNat, List.mem_range.mpr (by omega), by omega⟩

def CebirselSistem (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri) : Prop :=
  (∀ oda : Oda,
    (oda.val < vazife.baslangic.length →
      d.deger 0 oda = ((vazife.baslangic.getD oda.val 0 : Nat) : Int) ∧ d.dolu 0 oda = 1) ∧
    (vazife.baslangic.length ≤ oda.val → d.deger 0 oda = 0 ∧ d.dolu 0 oda = 0)) ∧
  (∀ zaman, zaman ≤ sure → ∀ oda, IkiliAnahtar (d.dolu zaman oda)) ∧
  (∀ zaman, 1 ≤ zaman → zaman ≤ sure →
    (∀ oda, IkiliAnahtar (d.oku1 zaman oda) ∧ IkiliAnahtar (d.oku2 zaman oda) ∧ IkiliAnahtar (d.yaz zaman oda)) ∧
    IkiliAnahtar (d.topla zaman) ∧ IkiliAnahtar (d.cikar zaman) ∧ IkiliAnahtar (d.carp zaman) ∧
    IkiliAnahtar (d.bol zaman) ∧
    OdaToplami (d.oku1 zaman) = 1 ∧ OdaToplami (d.oku2 zaman) = 1 ∧ OdaToplami (d.yaz zaman) = 1 ∧
    (∀ oda, d.oku1 zaman oda * (1 - d.dolu (zaman - 1) oda) = 0) ∧
    (∀ oda, d.oku2 zaman oda * (1 - d.dolu (zaman - 1) oda) = 0) ∧
    d.birinci zaman = OdaToplami (fun oda => d.oku1 zaman oda * d.deger (zaman - 1) oda) ∧
    d.ikinci zaman = OdaToplami (fun oda => d.oku2 zaman oda * d.deger (zaman - 1) oda) ∧
    d.topla zaman + d.cikar zaman + d.carp zaman + d.bol zaman = 1 ∧
    d.topla zaman * (d.sonuc zaman - d.birinci zaman - d.ikinci zaman) +
      d.cikar zaman * (d.sonuc zaman + d.ikinci zaman - d.birinci zaman) +
      d.carp zaman * (d.sonuc zaman - d.birinci zaman * d.ikinci zaman) +
      d.bol zaman * (d.sonuc zaman * d.ikinci zaman - d.birinci zaman) = 0 ∧
    aralikPolinomu vazife.sinir (d.sonuc zaman) = 0 ∧
    (∀ oda, d.deger zaman oda = (1 - d.yaz zaman oda) * d.deger (zaman - 1) oda + d.yaz zaman oda * d.sonuc zaman ∧
      d.dolu zaman oda = d.dolu (zaman - 1) oda + d.yaz zaman oda * (1 - d.dolu (zaman - 1) oda))) ∧
  (∀ istenen, istenen ∈ vazife.hedef → istenen ∉ vazife.baslangic →
    carpimListesi ((List.range sure).map (fun sira => d.sonuc (sira + 1) - (istenen : Int))) = 0)

theorem cebirsel_sistem_denklik (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri) :
    CebirselSistem vazife sure d ↔ DenklemSistemi vazife sure d := by
  unfold CebirselSistem DenklemSistemi
  simp only [aralik_polinomu_sifir_iff, and_assoc]


theorem liste_toplami_fark (liste : List Oda) (birinci ikinci : Oda → Int) :
    (liste.map (fun oda => birinci oda - ikinci oda)).sum = (liste.map birinci).sum - (liste.map ikinci).sum := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rw [ilerle]
      omega

theorem liste_toplami_kat (liste : List Oda) (kat : Int) (fonksiyon : Oda → Int) :
    (liste.map (fun oda => kat * fonksiyon oda)).sum = kat * (liste.map fonksiyon).sum := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      simp only [List.map_cons, List.sum_cons]
      rw [ilerle, Int.mul_add]

theorem oda_toplami_fark (birinci ikinci : Oda → Int) :
    OdaToplami (fun oda => birinci oda - ikinci oda) = OdaToplami birinci - OdaToplami ikinci :=
  liste_toplami_fark _ _ _

theorem oda_toplami_kat (kat : Int) (fonksiyon : Oda → Int) :
    OdaToplami (fun oda => kat * fonksiyon oda) = kat * OdaToplami fonksiyon :=
  liste_toplami_kat _ _ _

def izdusumMatrisi (yaz : Oda → Int) (satir sutun : Oda) : Int :=
  (if sutun = satir then 1 else 0) - yaz satir * yaz sutun

theorem izdusum_etkisi (yaz : Oda → Int) (ikili : ∀ oda, yaz oda = 0 ∨ yaz oda = 1)
    (toplam : OdaToplami yaz = 1) (kisi : Oda → Int) (satir : Oda) :
    OdaToplami (fun sutun => izdusumMatrisi yaz satir sutun * kisi sutun) =
      kisi satir - yaz satir * kisi (seciliOda yaz) := by
  have gosterge := anahtar_gosterge yaz ikili toplam
  have ayrim : (fun sutun => izdusumMatrisi yaz satir sutun * kisi sutun) =
      (fun sutun => (if sutun = satir then kisi sutun else 0) -
        yaz satir * (if sutun = seciliOda yaz then kisi sutun else 0)) := by
    funext sutun
    unfold izdusumMatrisi
    rw [gosterge sutun, gosterge satir]
    by_cases a : sutun = satir <;> by_cases b : sutun = seciliOda yaz <;> by_cases c : satir = seciliOda yaz <;>
      simp_all [Int.sub_mul]
  rw [ayrim, oda_toplami_fark, oda_toplami_kat, oda_toplami_gosterge, oda_toplami_gosterge]

theorem adim_afin_donusumdur (yaz deger : Oda → Int) (sonuc : Int)
    (ikili : ∀ oda, yaz oda = 0 ∨ yaz oda = 1) (toplam : OdaToplami yaz = 1) (oda : Oda) :
    (1 - yaz oda) * deger oda + yaz oda * sonuc =
      OdaToplami (fun sutun => izdusumMatrisi yaz oda sutun * deger sutun) + yaz oda * sonuc := by
  rw [izdusum_etkisi yaz ikili toplam deger oda]
  have gosterge := anahtar_gosterge yaz ikili toplam oda
  by_cases e : oda = seciliOda yaz
  · rw [if_pos e] at gosterge
    rw [gosterge, ← e]
    omega
  · rw [if_neg e] at gosterge
    rw [gosterge]
    omega

theorem izdusum_idempotandir (yaz : Oda → Int) (ikili : ∀ oda, yaz oda = 0 ∨ yaz oda = 1)
    (toplam : OdaToplami yaz = 1) (satir sutun : Oda) :
    OdaToplami (fun ara => izdusumMatrisi yaz satir ara * izdusumMatrisi yaz ara sutun) =
      izdusumMatrisi yaz satir sutun := by
  rw [izdusum_etkisi yaz ikili toplam (fun ara => izdusumMatrisi yaz ara sutun) satir]
  have gosterge := anahtar_gosterge yaz ikili toplam
  unfold izdusumMatrisi
  have secili := (secili_oda_ozelligi yaz ikili toplam).1
  by_cases e : sutun = seciliOda yaz
  · rw [gosterge sutun, if_pos e]
    rw [e] at *
    simp [secili]
  · rw [gosterge sutun, if_neg e]
    simp


theorem cebirsel_adim_afindir (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (sistem : CebirselSistem vazife sure d) (zaman : Nat) (alt : 1 ≤ zaman) (ust : zaman ≤ sure) (oda : Oda) :
    d.deger zaman oda =
      OdaToplami (fun sutun => izdusumMatrisi (d.yaz zaman) oda sutun * d.deger (zaman - 1) sutun) +
        d.yaz zaman oda * d.sonuc zaman := by
  obtain ⟨_, _, adim, _⟩ := sistem
  obtain ⟨anahtarlar, _, _, _, _, _, _, yazToplam, _, _, _, _, _, _, _, guncelleme⟩ := adim zaman alt ust
  have ikili : ∀ o, d.yaz zaman o = 0 ∨ d.yaz zaman o = 1 :=
    fun o => (ikili_anahtar_iff _).mp (anahtarlar o).2.2
  rw [(guncelleme oda).1]
  exact adim_afin_donusumdur (d.yaz zaman) (d.deger (zaman - 1)) (d.sonuc zaman) ikili yazToplam oda



def EnKucukSure (vazife : Vazife) (sure : Nat) : Prop :=
  (∃ degiskenler, CebirselSistem vazife sure degiskenler) ∧
    ∀ kisa, kisa < sure → ¬ ∃ degiskenler, CebirselSistem vazife kisa degiskenler

theorem en_kucuk_sure_en_iyidir (vazife : Vazife) (sure : Nat) (vazifeTamam : vazifeGecerli vazife = true)
    (sinirli : sure ≤ 4096) (en : EnKucukSure vazife sure) :
    (∃ komutlar, komutlar.length = sure ∧ gecerliCozum vazife komutlar = true) ∧
      ∀ komutlar, gecerliCozum vazife komutlar = true → sure ≤ komutlar.length := by
  obtain ⟨⟨degiskenler, sistem⟩, kisaYok⟩ := en
  refine ⟨program_denklem_cozumunden vazife sure degiskenler vazifeTamam sinirli
    ((cebirsel_sistem_denklik vazife sure degiskenler).mp sistem), ?_⟩
  intro komutlar gecerli
  refine Classical.byContradiction (fun kisa => ?_)
  obtain ⟨degisken, sistemKisa⟩ := denklem_cozumu_programdan vazife komutlar gecerli
  exact kisaYok komutlar.length (by omega)
    ⟨degisken, (cebirsel_sistem_denklik vazife komutlar.length degisken).mpr sistemKisa⟩

theorem program_en_iyi_ise_sure_en_kucuktur (vazife : Vazife) (sure : Nat)
    (vazifeTamam : vazifeGecerli vazife = true) (sinirli : sure ≤ 4096)
    (var : ∃ komutlar, komutlar.length = sure ∧ gecerliCozum vazife komutlar = true)
    (alt : ∀ komutlar, gecerliCozum vazife komutlar = true → sure ≤ komutlar.length) :
    EnKucukSure vazife sure := by
  obtain ⟨komutlar, uzunluk, gecerli⟩ := var
  refine ⟨?_, ?_⟩
  · obtain ⟨degisken, sistem⟩ := denklem_cozumu_programdan vazife komutlar gecerli
    rw [uzunluk] at sistem
    exact ⟨degisken, (cebirsel_sistem_denklik vazife sure degisken).mpr sistem⟩
  · intro kisa kisaMi ⟨degisken, sistem⟩
    obtain ⟨kisaKomutlar, kisaUzunluk, kisaGecerli⟩ := program_denklem_cozumunden vazife kisa degisken vazifeTamam
      (by omega) ((cebirsel_sistem_denklik vazife kisa degisken).mp sistem)
    have := alt kisaKomutlar kisaGecerli
    omega

def odaIndisFormu (yaz : Oda → Int) : Int := OdaToplami (fun oda => (oda.val : Int) * yaz oda)

theorem oda_indis_formu_seciliyi_verir (yaz : Oda → Int) (ikili : ∀ oda, yaz oda = 0 ∨ yaz oda = 1)
    (toplam : OdaToplami yaz = 1) : odaIndisFormu yaz = ((seciliOda yaz).val : Int) := by
  have ayrim : (fun oda : Oda => (oda.val : Int) * yaz oda) =
      (fun oda => if oda = seciliOda yaz then (oda.val : Int) else 0) := by
    funext oda
    rw [anahtar_gosterge yaz ikili toplam oda]
    by_cases e : oda = seciliOda yaz <;> simp [e]
  unfold odaIndisFormu
  rw [ayrim]
  exact oda_toplami_gosterge (seciliOda yaz) (fun oda => (oda.val : Int))

def odaCozumu (indis : Int) : Oda := ⟨indis.toNat % 48, Nat.mod_lt _ (by decide)⟩

theorem oda_cozumu_seciliyi_verir (yaz : Oda → Int) (ikili : ∀ oda, yaz oda = 0 ∨ yaz oda = 1)
    (toplam : OdaToplami yaz = 1) : odaCozumu (odaIndisFormu yaz) = seciliOda yaz := by
  rw [oda_indis_formu_seciliyi_verir yaz ikili toplam]
  apply Fin.ext
  show (((seciliOda yaz).val : Int)).toNat % 48 = (seciliOda yaz).val
  have := (seciliOda yaz).isLt
  simp only [Int.toNat_natCast]
  exact Nat.mod_eq_of_lt this

def islemIndisFormu (d : DenklemDegiskenleri) (zaman : Nat) : Int :=
  d.cikar zaman + 2 * d.carp zaman + 3 * d.bol zaman

def islemCozumu (indis : Int) : Islem :=
  match indis with
  | 0 => Islem.topla
  | 1 => Islem.cikar
  | 2 => Islem.carp
  | _ => Islem.bol

def cebirselKomut (d : DenklemDegiskenleri) (zaman : Nat) : Komut :=
  ⟨islemCozumu (islemIndisFormu d zaman), odaCozumu (odaIndisFormu (d.oku1 zaman)),
    odaCozumu (odaIndisFormu (d.oku2 zaman)), odaCozumu (odaIndisFormu (d.yaz zaman))⟩

theorem cebirsel_komut_esittir (d : DenklemDegiskenleri) (zaman : Nat)
    (t : IkiliAnahtar (d.topla zaman)) (c : IkiliAnahtar (d.cikar zaman)) (p : IkiliAnahtar (d.carp zaman))
    (b : IkiliAnahtar (d.bol zaman))
    (toplamBir : d.topla zaman + d.cikar zaman + d.carp zaman + d.bol zaman = 1)
    (ikili1 : ∀ oda, d.oku1 zaman oda = 0 ∨ d.oku1 zaman oda = 1) (s1 : OdaToplami (d.oku1 zaman) = 1)
    (ikili2 : ∀ oda, d.oku2 zaman oda = 0 ∨ d.oku2 zaman oda = 1) (s2 : OdaToplami (d.oku2 zaman) = 1)
    (ikili3 : ∀ oda, d.yaz zaman oda = 0 ∨ d.yaz zaman oda = 1) (s3 : OdaToplami (d.yaz zaman) = 1) :
    cebirselKomut d zaman = denklemKomutu d zaman := by
  have ht := (ikili_anahtar_iff _).mp t
  have hc := (ikili_anahtar_iff _).mp c
  have hp := (ikili_anahtar_iff _).mp p
  have hb := (ikili_anahtar_iff _).mp b
  unfold cebirselKomut denklemKomutu
  rw [oda_cozumu_seciliyi_verir _ ikili1 s1, oda_cozumu_seciliyi_verir _ ikili2 s2,
    oda_cozumu_seciliyi_verir _ ikili3 s3]
  have operasyon : (d.topla zaman = 1 ∧ d.cikar zaman = 0 ∧ d.carp zaman = 0 ∧ d.bol zaman = 0) ∨
      (d.topla zaman = 0 ∧ d.cikar zaman = 1 ∧ d.carp zaman = 0 ∧ d.bol zaman = 0) ∨
      (d.topla zaman = 0 ∧ d.cikar zaman = 0 ∧ d.carp zaman = 1 ∧ d.bol zaman = 0) ∨
      (d.topla zaman = 0 ∧ d.cikar zaman = 0 ∧ d.carp zaman = 0 ∧ d.bol zaman = 1) := by omega
  rcases operasyon with ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩ | ⟨e1, e2, e3, e4⟩ <;>
    simp [islemIndisFormu, islemCozumu, e1, e2, e3, e4]


def cebirselProgram (d : DenklemDegiskenleri) (sure : Nat) : List Komut :=
  (List.range sure).map (fun sira => cebirselKomut d (sira + 1))

theorem cebirsel_program_esittir (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (sistem : CebirselSistem vazife sure d) : cebirselProgram d sure = denklemProgrami d sure := by
  unfold cebirselProgram denklemProgrami
  apply List.map_congr_left
  intro sira uye
  have kisa := List.mem_range.mp uye
  obtain ⟨anahtarlar, tI, cI, pI, bI, s1, s2, s3, _, _, _, _, toplamBir, _⟩ :=
    sistem.2.2.1 (sira + 1) (by omega) (by omega)
  exact cebirsel_komut_esittir d (sira + 1) tI cI pI bI toplamBir
    (fun o => (ikili_anahtar_iff _).mp (anahtarlar o).1) s1
    (fun o => (ikili_anahtar_iff _).mp (anahtarlar o).2.1) s2
    (fun o => (ikili_anahtar_iff _).mp (anahtarlar o).2.2) s3

theorem cebirsel_program_gecerlidir (vazife : Vazife) (sure : Nat) (d : DenklemDegiskenleri)
    (vazifeTamam : vazifeGecerli vazife = true) (sinirli : sure ≤ 4096)
    (sistem : CebirselSistem vazife sure d) :
    (cebirselProgram d sure).length = sure ∧ gecerliCozum vazife (cebirselProgram d sure) = true := by
  have denklem := (cebirsel_sistem_denklik vazife sure d).mp sistem
  have esit := cebirsel_program_esittir vazife sure d sistem
  have uzunluk : (cebirselProgram d sure).length = sure := by simp [cebirselProgram]
  refine ⟨uzunluk, ?_⟩
  rw [esit]
  obtain ⟨durum, kosu, _⟩ := denklem_programi_kosusu vazife sure d vazifeTamam denklem sure (Nat.le_refl _)
  rw [List.take_of_length_le (by simp [denklemProgrami])] at kosu
  refine kosudan_gecerli vazife _ durum _ vazifeTamam (by simp [denklemProgrami]; omega) kosu ?_
  intro istenen uye
  by_cases ilkte : istenen ∈ vazife.baslangic
  · exact Or.inl ilkte
  · right
    have sifir := denklem.2.2.2 istenen uye ilkte
    have uyeSifir := carpim_listesi_sifir_ters _ sifir
    obtain ⟨sira, siraUye, esitlik⟩ := List.mem_map.mp uyeSifir
    apply List.mem_map.mpr
    exact ⟨sira, siraUye, by omega⟩


abbrev Vektor := Oda → Int

def durumVektoru (durum : Durum) : Vektor := fun oda => (((durum oda).getD 0 : Nat) : Int)

def DurumGecerli (sinir : Nat) (durum : Durum) : Prop :=
  ∀ oda sayi, durum oda = some sayi → 1 ≤ sayi ∧ sayi ≤ sinir

def gosterge (yer : Oda) : Oda → Int := fun oda => if oda = yer then 1 else 0

theorem gosterge_ikili (yer : Oda) : ∀ oda, gosterge yer oda = 0 ∨ gosterge yer oda = 1 := by
  intro oda
  unfold gosterge
  by_cases e : oda = yer <;> simp [e]

theorem yer_gosterge_toplami (yer : Oda) : OdaToplami (gosterge yer) = 1 :=
  oda_toplami_gosterge yer (fun _ => 1)

theorem secili_gosterge (yer : Oda) : seciliOda (gosterge yer) = yer := by
  have bir := (secili_oda_ozelligi (gosterge yer) (gosterge_ikili yer) (yer_gosterge_toplami yer)).1
  have h : gosterge yer (seciliOda (gosterge yer)) = if seciliOda (gosterge yer) = yer then 1 else 0 := rfl
  rw [h] at bir
  by_cases e : seciliOda (gosterge yer) = yer
  · exact e
  · rw [if_neg e] at bir
    omega

theorem afin_gosterge (yer : Oda) (x : Vektor) (r : Int) (oda : Oda) :
    OdaToplami (fun sutun => izdusumMatrisi (gosterge yer) oda sutun * x sutun) + gosterge yer oda * r =
      if oda = yer then r else x oda := by
  rw [← adim_afin_donusumdur (gosterge yer) x r (gosterge_ikili yer) (yer_gosterge_toplami yer) oda]
  unfold gosterge
  by_cases e : oda = yer <;> simp [e]

def islemKaidesiDenklemi : Islem → Int → Int → Int → Prop
  | Islem.topla, birinci, ikinci, sonuc => sonuc = birinci + ikinci
  | Islem.cikar, birinci, ikinci, sonuc => sonuc + ikinci = birinci
  | Islem.carp, birinci, ikinci, sonuc => sonuc = birinci * ikinci
  | Islem.bol, birinci, ikinci, sonuc => sonuc * ikinci = birinci

theorem islem_sonucu_cebirsel (sinir : Nat) (islem : Islem) (birinci ikinci sonuc : Nat)
    (bir : 1 ≤ birinci ∧ birinci ≤ sinir) (iki : 1 ≤ ikinci ∧ ikinci ≤ sinir) :
    islemSonucu sinir islem birinci ikinci = some sonuc ↔
      islemKaidesiDenklemi islem (birinci : Int) (ikinci : Int) (sonuc : Int) ∧ 1 ≤ (sonuc : Int) ∧ (sonuc : Int) ≤ sinir := by
  rw [islemSonucu_kaide_uc]
  cases islem
  · simp only [KaideUc, islemKaidesiDenklemi]
    omega
  · simp only [KaideUc, islemKaidesiDenklemi]
    omega
  · simp only [KaideUc, islemKaidesiDenklemi]
    constructor
    · rintro ⟨a, b, c, d⟩
      refine ⟨by exact_mod_cast c, by omega, by omega⟩
    · rintro ⟨c, a, b⟩
      have : sonuc = birinci * ikinci := by exact_mod_cast c
      refine ⟨by omega, by omega, this, by omega⟩
  · simp only [KaideUc, islemKaidesiDenklemi]
    constructor
    · rintro ⟨a, b, c, d⟩
      refine ⟨by exact_mod_cast c, by omega, by omega⟩
    · rintro ⟨c, a, b⟩
      have : sonuc * ikinci = birinci := by exact_mod_cast c
      refine ⟨by omega, by omega, this, by omega⟩

def AdimIliskisi (sinir : Nat) (komut : Komut) (x yeni : Vektor) (sonuc : Int) : Prop :=
  aralikPolinomu sinir (x komut.kaynak1) = 0 ∧ aralikPolinomu sinir (x komut.kaynak2) = 0 ∧
  islemKaidesiDenklemi komut.islem (x komut.kaynak1) (x komut.kaynak2) sonuc ∧
  aralikPolinomu sinir sonuc = 0 ∧
  ∀ oda, yeni oda = OdaToplami (fun sutun => izdusumMatrisi (gosterge komut.yazilan) oda sutun * x sutun) +
    gosterge komut.yazilan oda * sonuc


theorem vektor_yazimi (durum : Durum) (yer : Oda) (sonuc : Nat) (oda : Oda) :
    durumVektoru (durumYaz durum yer sonuc) oda = if oda = yer then (sonuc : Int) else durumVektoru durum oda := by
  unfold durumVektoru durumYaz
  by_cases e : oda = yer <;> simp [e]

theorem komut_cebirsel_ileri (sinir : Nat) (durum yeniDurum : Durum) (komut : Komut) (sonuc : Nat)
    (gecerli : DurumGecerli sinir durum)
    (uygula : komutUygula sinir durum komut = some (yeniDurum, sonuc)) :
    AdimIliskisi sinir komut (durumVektoru durum) (durumVektoru yeniDurum) (sonuc : Int) := by
  unfold komutUygula at uygula
  cases h1 : durum komut.kaynak1 with
  | none => rw [h1] at uygula; simp at uygula
  | some birinci =>
      cases h2 : durum komut.kaynak2 with
      | none => rw [h1, h2] at uygula; simp at uygula
      | some ikinci =>
          rw [h1, h2] at uygula
          simp only [] at uygula
          cases hs : islemSonucu sinir komut.islem birinci ikinci with
          | none => rw [hs] at uygula; simp at uygula
          | some yeniSayi =>
              rw [hs] at uygula
              simp only [Option.some.injEq, Prod.mk.injEq] at uygula
              obtain ⟨yeniEsit, sonucEsit⟩ := uygula
              subst yeniEsit
              subst sonucEsit
              have bir := gecerli _ _ h1
              have iki := gecerli _ _ h2
              have cebir := (islem_sonucu_cebirsel sinir komut.islem birinci ikinci yeniSayi bir iki).mp hs
              refine ⟨?_, ?_, ?_, ?_, ?_⟩
              · apply (aralik_polinomu_sifir_iff _ _).mpr
                simp only [durumVektoru, h1, Option.getD_some]
                omega
              · apply (aralik_polinomu_sifir_iff _ _).mpr
                simp only [durumVektoru, h2, Option.getD_some]
                omega
              · simp only [durumVektoru, h1, h2, Option.getD_some]
                exact cebir.1
              · exact (aralik_polinomu_sifir_iff _ _).mpr ⟨cebir.2.1, cebir.2.2⟩
              · intro oda
                rw [afin_gosterge, vektor_yazimi]

theorem komut_cebirsel_geri (sinir : Nat) (durum : Durum) (komut : Komut) (yeni : Vektor) (sonuc : Int)
    (gecerli : DurumGecerli sinir durum)
    (iliski : AdimIliskisi sinir komut (durumVektoru durum) yeni sonuc) :
    komutUygula sinir durum komut = some (durumYaz durum komut.yazilan sonuc.toNat, sonuc.toNat) ∧
      durumVektoru (durumYaz durum komut.yazilan sonuc.toNat) = yeni := by
  obtain ⟨a1, a2, denklem, aS, guncelle⟩ := iliski
  have r1 := (aralik_polinomu_sifir_iff _ _).mp a1
  have r2 := (aralik_polinomu_sifir_iff _ _).mp a2
  have rs := (aralik_polinomu_sifir_iff _ _).mp aS
  cases h1 : durum komut.kaynak1 with
  | none => simp [durumVektoru, h1] at r1
  | some birinci =>
      cases h2 : durum komut.kaynak2 with
      | none => simp [durumVektoru, h2] at r2
      | some ikinci =>
          simp only [durumVektoru, h1, h2, Option.getD_some] at r1 r2 denklem
          have sonucDogal : ((sonuc.toNat : Nat) : Int) = sonuc := Int.toNat_of_nonneg (by omega)
          have hesap : islemSonucu sinir komut.islem birinci ikinci = some sonuc.toNat := by
            apply (islem_sonucu_cebirsel sinir komut.islem birinci ikinci sonuc.toNat
              ⟨by omega, by omega⟩ ⟨by omega, by omega⟩).mpr
            rw [sonucDogal]
            exact ⟨denklem, rs.1, rs.2⟩
          refine ⟨?_, ?_⟩
          · unfold komutUygula
            rw [h1, h2]
            simp only []
            rw [hesap]
          · funext oda
            rw [guncelle oda, afin_gosterge, vektor_yazimi, sonucDogal]


def IzIliskisi (sinir : Nat) : List Komut → Vektor → List Nat → Vektor → Prop
  | [], baslangic, sonuclar, son => son = baslangic ∧ sonuclar = []
  | komut :: kalan, baslangic, sonuclar, son =>
      ∃ (ara : Vektor) (sonuc : Nat) (sonucKalan : List Nat), AdimIliskisi sinir komut baslangic ara (sonuc : Int) ∧
        sonuclar = sonuc :: sonucKalan ∧ IzIliskisi sinir kalan ara sonucKalan son

theorem durum_gecerli_adim (sinir : Nat) (durum yeniDurum : Durum) (komut : Komut) (sonuc : Nat)
    (gecerli : DurumGecerli sinir durum)
    (uygula : komutUygula sinir durum komut = some (yeniDurum, sonuc)) : DurumGecerli sinir yeniDurum := by
  unfold komutUygula at uygula
  cases h1 : durum komut.kaynak1 with
  | none => rw [h1] at uygula; simp at uygula
  | some birinci =>
      cases h2 : durum komut.kaynak2 with
      | none => rw [h1, h2] at uygula; simp at uygula
      | some ikinci =>
          rw [h1, h2] at uygula
          simp only [] at uygula
          cases hs : islemSonucu sinir komut.islem birinci ikinci with
          | none => rw [hs] at uygula; simp at uygula
          | some yeniSayi =>
              rw [hs] at uygula
              simp only [Option.some.injEq, Prod.mk.injEq] at uygula
              obtain ⟨yeniEsit, sonucEsit⟩ := uygula
              subst yeniEsit
              subst sonucEsit
              have kaide := (islemSonucu_kaide_uc _ _ _ _ _).mp hs
              intro oda sayi var
              unfold durumYaz at var
              by_cases e : oda = komut.yazilan
              · rw [if_pos e] at var
                cases var
                exact ⟨kaide.1, kaide.2.1⟩
              · rw [if_neg e] at var
                exact gecerli oda sayi var

theorem program_cebirsel_ileri (sinir : Nat) :
    ∀ (komutlar : List Komut) (durum : Durum) (birikmis : List Nat) (sonDurum : Durum) (tum : List Nat),
      DurumGecerli sinir durum →
      programCalistir sinir komutlar durum birikmis = some (sonDurum, tum) →
      ∃ sonuclar, tum = birikmis ++ sonuclar ∧
        IzIliskisi sinir komutlar (durumVektoru durum) sonuclar (durumVektoru sonDurum) ∧
        DurumGecerli sinir sonDurum := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro durum birikmis sonDurum tum gecerli kosu
      simp only [programCalistir, Option.some.injEq, Prod.mk.injEq] at kosu
      obtain ⟨d, t⟩ := kosu
      subst d; subst t
      exact ⟨[], by simp, ⟨rfl, rfl⟩, gecerli⟩
  | cons komut kalan ilerle =>
      intro durum birikmis sonDurum tum gecerli kosu
      simp only [programCalistir] at kosu
      cases uygula : komutUygula sinir durum komut with
      | none => rw [uygula] at kosu; simp at kosu
      | some cift =>
          obtain ⟨yeni, sonuc⟩ := cift
          rw [uygula] at kosu
          simp only [] at kosu
          have yeniGecerli := durum_gecerli_adim sinir durum yeni komut sonuc gecerli uygula
          obtain ⟨sonuclar, tumEsit, iz, sonGecerli⟩ := ilerle yeni (birikmis ++ [sonuc]) sonDurum tum yeniGecerli kosu
          refine ⟨sonuc :: sonuclar, by rw [tumEsit]; simp, ?_, sonGecerli⟩
          exact ⟨durumVektoru yeni, sonuc, sonuclar, komut_cebirsel_ileri sinir durum yeni komut sonuc gecerli uygula,
            rfl, iz⟩

theorem program_cebirsel_geri (sinir : Nat) :
    ∀ (komutlar : List Komut) (durum : Durum) (birikmis sonuclar : List Nat) (son : Vektor),
      DurumGecerli sinir durum →
      IzIliskisi sinir komutlar (durumVektoru durum) sonuclar son →
      ∃ sonDurum, programCalistir sinir komutlar durum birikmis = some (sonDurum, birikmis ++ sonuclar) ∧
        durumVektoru sonDurum = son := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro durum birikmis sonuclar son gecerli iz
      obtain ⟨sonEsit, sonuclarBos⟩ := iz
      subst sonuclarBos
      exact ⟨durum, by simp [programCalistir], sonEsit.symm⟩
  | cons komut kalan ilerle =>
      intro durum birikmis sonuclar son gecerli iz
      obtain ⟨ara, sonuc, sonucKalan, adim, sonuclarEsit, kalanIz⟩ := iz
      subst sonuclarEsit
      obtain ⟨uygula, vektorEsit⟩ := komut_cebirsel_geri sinir durum komut ara (sonuc : Int) gecerli adim
      simp only [Int.toNat_natCast] at uygula vektorEsit
      have yeniGecerli := durum_gecerli_adim sinir durum _ komut sonuc gecerli uygula
      rw [← vektorEsit] at kalanIz
      obtain ⟨sonDurum, kosu, vektor⟩ := ilerle _ (birikmis ++ [sonuc]) sonucKalan son yeniGecerli kalanIz
      refine ⟨sonDurum, ?_, vektor⟩
      simp only [programCalistir, uygula]
      rw [kosu]
      simp


abbrev Indis := Option Oda

def indisler : List Indis := none :: (List.finRange 48).map some

def genisletVektor (x : Vektor) : Indis → Int
  | none => 1
  | some oda => x oda

def adimMatrisi (yer : Oda) (sonuc : Int) : Indis → Indis → Int
  | some satir, some sutun => izdusumMatrisi (gosterge yer) satir sutun
  | some satir, none => gosterge yer satir * sonuc
  | none, some _ => 0
  | none, none => 1

def matrisUygula (matris : Indis → Indis → Int) (vektor : Indis → Int) : Indis → Int :=
  fun satir => (indisler.map (fun sutun => matris satir sutun * vektor sutun)).sum

theorem adim_matrisi_uygulamasi (yer : Oda) (sonuc : Int) (x : Vektor) :
    matrisUygula (adimMatrisi yer sonuc) (genisletVektor x) =
      genisletVektor (fun oda =>
        OdaToplami (fun sutun => izdusumMatrisi (gosterge yer) oda sutun * x sutun) + gosterge yer oda * sonuc) := by
  funext satir
  unfold matrisUygula indisler
  rw [List.map_cons, List.sum_cons, List.map_map]
  cases satir with
  | none =>
      have sifir : ((List.finRange 48).map ((fun sutun => adimMatrisi yer sonuc none sutun * genisletVektor x sutun) ∘ some)).sum = 0 := by
        have : ((List.finRange 48).map ((fun sutun => adimMatrisi yer sonuc none sutun * genisletVektor x sutun) ∘ some))
            = (List.finRange 48).map (fun oda => (0 : Int)) := by
          apply List.map_congr_left
          intro oda _
          simp [adimMatrisi, genisletVektor]
        rw [this]
        exact sifir_toplami_tam _ (fun _ => 0) (fun _ _ => rfl)
      rw [sifir]
      simp [adimMatrisi, genisletVektor]
  | some oda =>
      have toplam : ((List.finRange 48).map ((fun sutun => adimMatrisi yer sonuc (some oda) sutun * genisletVektor x sutun) ∘ some)).sum
          = OdaToplami (fun sutun => izdusumMatrisi (gosterge yer) oda sutun * x sutun) := by
        unfold OdaToplami
        rfl
      rw [toplam]
      simp only [adimMatrisi, genisletVektor, Int.mul_one]
      omega

def matrisDizisi (komutlar : List Komut) (sonuclar : List Nat) : List (Indis → Indis → Int) :=
  List.zipWith (fun (komut : Komut) (sonuc : Nat) => adimMatrisi komut.yazilan (sonuc : Int)) komutlar sonuclar

def matrisleriUygula : List (Indis → Indis → Int) → (Indis → Int) → (Indis → Int)
  | [], vektor => vektor
  | matris :: kalan, vektor => matrisleriUygula kalan (matrisUygula matris vektor)

theorem program_matris_carpimidir (sinir : Nat) :
    ∀ (komutlar : List Komut) (baslangic : Vektor) (sonuclar : List Nat) (son : Vektor),
      IzIliskisi sinir komutlar baslangic sonuclar son →
      genisletVektor son = matrisleriUygula (matrisDizisi komutlar sonuclar) (genisletVektor baslangic) := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro baslangic sonuclar son iz
      obtain ⟨sonEsit, sonuclarBos⟩ := iz
      subst sonuclarBos
      subst sonEsit
      rfl
  | cons komut kalan ilerle =>
      intro baslangic sonuclar son iz
      obtain ⟨ara, sonuc, sonucKalan, adim, sonuclarEsit, kalanIz⟩ := iz
      subst sonuclarEsit
      have uygulama := adim_matrisi_uygulamasi komut.yazilan (sonuc : Int) baslangic
      have araEsit : ara = (fun oda =>
          OdaToplami (fun sutun => izdusumMatrisi (gosterge komut.yazilan) oda sutun * baslangic sutun) +
            gosterge komut.yazilan oda * (sonuc : Int)) := funext adim.2.2.2.2
      rw [← araEsit] at uygulama
      simp only [matrisDizisi, List.zipWith_cons_cons, matrisleriUygula]
      rw [uygulama]
      exact ilerle ara sonucKalan son kalanIz

theorem baslangic_durum_gecerlidir (vazife : Vazife) (vazifeTamam : vazifeGecerli vazife = true) :
    DurumGecerli vazife.sinir (durumBaslangic vazife) := by
  intro oda sayi var
  unfold durumBaslangic at var
  obtain ⟨kisa, esit⟩ := List.getElem?_eq_some_iff.mp var
  have pozitif := baslangic_pozitif vazife vazifeTamam oda.val kisa
  unfold vazifeGecerli at vazifeTamam
  simp only [Bool.and_eq_true, decide_eq_true_eq] at vazifeTamam
  have evrende := List.all_eq_true.mp vazifeTamam.1.1.2 _ (List.getElem_mem kisa)
  unfold evrendeMi at evrende
  simp only [decide_eq_true_eq] at evrende
  rw [esit] at pozitif evrende
  exact ⟨pozitif, evrende.2⟩

theorem gecerli_cozum_cebirseldir (vazife : Vazife) (komutlar : List Komut)
    (vazifeTamam : vazifeGecerli vazife = true) :
    gecerliCozum vazife komutlar = true ↔
      komutlar.length ≤ 4096 ∧ ∃ sonuclar son,
        IzIliskisi vazife.sinir komutlar (durumVektoru (durumBaslangic vazife)) sonuclar son ∧
        ∀ istenen, istenen ∈ vazife.hedef → istenen ∈ vazife.baslangic ∨ istenen ∈ sonuclar := by
  constructor
  · intro gecerli
    obtain ⟨sonDurum, ek, _, uzun, kosu, kapsama⟩ := gecerli_kosusu vazife komutlar gecerli
    obtain ⟨sonuclar, tumEsit, iz, _⟩ := program_cebirsel_ileri vazife.sinir komutlar (durumBaslangic vazife) []
      sonDurum ek (baslangic_durum_gecerlidir vazife vazifeTamam) kosu
    refine ⟨uzun, sonuclar, durumVektoru sonDurum, iz, ?_⟩
    intro istenen uye
    rw [tumEsit] at kapsama
    simpa using kapsama istenen uye
  · rintro ⟨uzun, sonuclar, son, iz, kapsama⟩
    obtain ⟨sonDurum, kosu, _⟩ := program_cebirsel_geri vazife.sinir komutlar (durumBaslangic vazife) []
      sonuclar son (baslangic_durum_gecerlidir vazife vazifeTamam) iz
    exact kosudan_gecerli vazife komutlar sonDurum ([] ++ sonuclar) vazifeTamam uzun kosu
      (by simpa using kapsama)


end HesapUzayi
