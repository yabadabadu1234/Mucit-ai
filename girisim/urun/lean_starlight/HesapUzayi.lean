set_option linter.deprecated false

namespace HesapUzayi

inductive Islem where
  | topla
  | cikar
  | carp
  | bol
  deriving DecidableEq, Repr

abbrev Oda := Fin 48

abbrev DegerAlani := Option Nat

abbrev Durum := Oda → DegerAlani

structure Vazife where
  baslangic : List Nat
  hedef : List Nat
  sinir : Nat

structure Komut where
  islem : Islem
  kaynak1 : Oda
  kaynak2 : Oda
  yazilan : Oda
  deriving DecidableEq

def evrendeMi (sinir sayi : Nat) : Bool :=
  decide (1 ≤ sayi ∧ sayi ≤ sinir)

def vazifeGecerli (vazife : Vazife) : Bool :=
  decide (1 ≤ vazife.sinir)
    && decide (1 ≤ vazife.baslangic.length ∧ vazife.baslangic.length ≤ 48)
    && vazife.baslangic.all (evrendeMi vazife.sinir)
    && decide (vazife.hedef ≠ [])
    && vazife.hedef.all (evrendeMi vazife.sinir)

def islemSonucu (sinir : Nat) : Islem → Nat → Nat → Option Nat
  | .topla, birinci, ikinci =>
      if evrendeMi sinir (birinci + ikinci) then some (birinci + ikinci) else none
  | .cikar, birinci, ikinci =>
      if ikinci < birinci ∧ evrendeMi sinir (birinci - ikinci) then some (birinci - ikinci) else none
  | .carp, birinci, ikinci =>
      if evrendeMi sinir (birinci * ikinci) then some (birinci * ikinci) else none
  | .bol, birinci, ikinci =>
      if 0 < ikinci ∧ birinci % ikinci = 0 ∧ evrendeMi sinir (birinci / ikinci)
      then some (birinci / ikinci) else none

def durumBaslangic (vazife : Vazife) : Durum :=
  fun oda => vazife.baslangic[oda.val]?

def durumYaz (durum : Durum) (yazilan : Oda) (sonuc : Nat) : Durum :=
  fun oda => if oda = yazilan then some sonuc else durum oda

def komutUygula (sinir : Nat) (durum : Durum) (komut : Komut) : Option (Durum × Nat) :=
  match durum komut.kaynak1, durum komut.kaynak2 with
  | some birinci, some ikinci =>
      match islemSonucu sinir komut.islem birinci ikinci with
      | some sonuc => some (durumYaz durum komut.yazilan sonuc, sonuc)
      | none => none
  | _, _ => none

def programCalistir (sinir : Nat) :
    List Komut → Durum → List Nat → Option (Durum × List Nat)
  | [], durum, sonuclar => some (durum, sonuclar)
  | komut :: kalan, durum, sonuclar =>
      match komutUygula sinir durum komut with
      | some (yeni, sonuc) => programCalistir sinir kalan yeni (sonuclar ++ [sonuc])
      | none => none

def turetilenCozum (vazife : Vazife) (komutlar : List Komut) : Option (List Nat) :=
  match programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] with
  | some (_, sonuclar) => some sonuclar
  | none => none

def gecmis (vazife : Vazife) (komutlar : List Komut) : Option (List Nat) :=
  match turetilenCozum vazife komutlar with
  | some sonuclar => some (vazife.baslangic ++ sonuclar)
  | none => none

def gecerliCozum (vazife : Vazife) (komutlar : List Komut) : Bool :=
  vazifeGecerli vazife
    && decide (komutlar.length ≤ 4096)
    && match gecmis vazife komutlar with
       | some hepsi => vazife.hedef.all (fun istenen => hepsi.contains istenen)
       | none => false

def canliSayilar (durum : Durum) : List Nat :=
  (List.finRange 48).filterMap durum

def doluOdaSayisi (durum : Durum) : Nat :=
  ((List.finRange 48).filter (fun oda => (durum oda).isSome)).length

def ilkMisalVazifesi : Vazife :=
  { baslangic := [2, 3], hedef := [266], sinir := 1000 }

def ilkMisalProgrami : List Komut :=
  [ { islem := .topla, kaynak1 := 0, kaynak2 := 1, yazilan := 2 },
    { islem := .topla, kaynak1 := 2, kaynak2 := 0, yazilan := 3 },
    { islem := .carp, kaynak1 := 2, kaynak2 := 3, yazilan := 4 },
    { islem := .topla, kaynak1 := 4, kaynak2 := 1, yazilan := 5 },
    { islem := .carp, kaynak1 := 5, kaynak2 := 3, yazilan := 6 } ]

theorem ilkMisal_gecerli : gecerliCozum ilkMisalVazifesi ilkMisalProgrami = true := by
  decide

theorem ilkMisal_turetilen :
    turetilenCozum ilkMisalVazifesi ilkMisalProgrami = some [5, 7, 35, 38, 266] := by
  decide


def KaideUc (sinir : Nat) (islem : Islem) (birinci ikinci sonuc : Nat) : Prop :=
  1 ≤ sonuc ∧ sonuc ≤ sinir ∧
  match islem with
  | .topla => sonuc = birinci + ikinci ∧ birinci + ikinci ≤ sinir
  | .cikar => sonuc = birinci - ikinci ∧ ikinci < birinci
  | .carp => sonuc = birinci * ikinci ∧ birinci * ikinci ≤ sinir
  | .bol => sonuc * ikinci = birinci ∧ 0 < ikinci

theorem islemSonucu_kaide_uc (sinir : Nat) (islem : Islem) (birinci ikinci sonuc : Nat) :
    islemSonucu sinir islem birinci ikinci = some sonuc ↔ KaideUc sinir islem birinci ikinci sonuc := by
  cases islem
  · unfold islemSonucu KaideUc evrendeMi
    simp only [decide_eq_true_eq]
    by_cases kosul : 1 ≤ birinci + ikinci ∧ birinci + ikinci ≤ sinir
    · rw [if_pos kosul]
      constructor
      · intro esitlik
        cases esitlik
        exact ⟨kosul.1, kosul.2, rfl, kosul.2⟩
      · intro hepsi
        rw [hepsi.2.2.1]
    · rw [if_neg kosul]
      constructor
      · intro bos
        cases bos
      · intro hepsi
        obtain ⟨ilk, ust, esitlik, sinirSart⟩ := hepsi
        exact absurd ⟨esitlik ▸ ilk, sinirSart⟩ kosul
  · unfold islemSonucu KaideUc evrendeMi
    simp only [decide_eq_true_eq]
    by_cases kosul : ikinci < birinci ∧ (1 ≤ birinci - ikinci ∧ birinci - ikinci ≤ sinir)
    · rw [if_pos kosul]
      constructor
      · intro esitlik
        cases esitlik
        exact ⟨kosul.2.1, kosul.2.2, rfl, kosul.1⟩
      · intro hepsi
        rw [hepsi.2.2.1]
    · rw [if_neg kosul]
      constructor
      · intro bos
        cases bos
      · intro hepsi
        obtain ⟨ilk, ust, esitlik, kucuk⟩ := hepsi
        exact absurd ⟨kucuk, esitlik ▸ ilk, esitlik ▸ ust⟩ kosul
  · unfold islemSonucu KaideUc evrendeMi
    simp only [decide_eq_true_eq]
    by_cases kosul : 1 ≤ birinci * ikinci ∧ birinci * ikinci ≤ sinir
    · rw [if_pos kosul]
      constructor
      · intro esitlik
        cases esitlik
        exact ⟨kosul.1, kosul.2, rfl, kosul.2⟩
      · intro hepsi
        rw [hepsi.2.2.1]
    · rw [if_neg kosul]
      constructor
      · intro bos
        cases bos
      · intro hepsi
        obtain ⟨ilk, ust, esitlik, sinirSart⟩ := hepsi
        exact absurd ⟨esitlik ▸ ilk, sinirSart⟩ kosul
  · unfold islemSonucu KaideUc evrendeMi
    simp only [decide_eq_true_eq]
    by_cases kosul : 0 < ikinci ∧ birinci % ikinci = 0 ∧ (1 ≤ birinci / ikinci ∧ birinci / ikinci ≤ sinir)
    · rw [if_pos kosul]
      constructor
      · intro esitlik
        cases esitlik
        exact ⟨kosul.2.2.1, kosul.2.2.2,
          Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero kosul.2.1), kosul.1⟩
      · intro hepsi
        have bolum : birinci / ikinci = sonuc := by
          rw [← hepsi.2.2.1]
          exact Nat.mul_div_cancel sonuc hepsi.2.2.2
        rw [bolum]
    · rw [if_neg kosul]
      constructor
      · intro bos
        cases bos
      · intro hepsi
        obtain ⟨ilk, ust, esitlik, pozitif⟩ := hepsi
        apply absurd _ kosul
        have bolunur : birinci % ikinci = 0 := by
          rw [← esitlik]
          exact Nat.mul_mod_left sonuc ikinci
        have bolum : birinci / ikinci = sonuc := by
          rw [← esitlik]
          exact Nat.mul_div_cancel sonuc pozitif
        exact ⟨pozitif, bolunur, by rw [bolum]; exact ⟨ilk, ust⟩⟩


def AdimKaidesi (sinir : Nat) (onceki sonraki : Durum) (komut : Komut) : Prop :=
  ∃ birinci ikinci sonuc,
    onceki komut.kaynak1 = some birinci ∧ onceki komut.kaynak2 = some ikinci ∧
    KaideUc sinir komut.islem birinci ikinci sonuc ∧
    sonraki komut.yazilan = some sonuc ∧
    ∀ oda, oda ≠ komut.yazilan → sonraki oda = onceki oda

theorem komutUygula_kaideleri_saglar (sinir : Nat) (onceki sonraki : Durum) (komut : Komut) (sonuc : Nat)
    (uygulama : komutUygula sinir onceki komut = some (sonraki, sonuc)) :
    AdimKaidesi sinir onceki sonraki komut ∧ sonraki komut.yazilan = some sonuc := by
  unfold komutUygula at uygulama
  split at uygulama
  · rename_i birinci ikinci bir iki
    split at uygulama
    · rename_i hesapDegeri
      cases uygulama
      have kaide := (islemSonucu_kaide_uc sinir komut.islem birinci ikinci sonuc).mp hesapDegeri
      refine ⟨⟨birinci, ikinci, sonuc, bir, iki, kaide, ?_, ?_⟩, ?_⟩
      · simp [durumYaz]
      · intro oda fark
        simp [durumYaz, fark]
      · simp [durumYaz]
    · cases uygulama
  · cases uygulama

theorem kaideleri_saglayan_komut_uygulanir (sinir : Nat) (onceki sonraki : Durum) (komut : Komut)
    (kaide : AdimKaidesi sinir onceki sonraki komut) :
    ∃ sonuc, komutUygula sinir onceki komut = some (sonraki, sonuc) := by
  obtain ⟨birinci, ikinci, sonuc, bir, iki, kaideUc, yazildi, degismedi⟩ := kaide
  refine ⟨sonuc, ?_⟩
  unfold komutUygula
  rw [bir, iki]
  simp only
  rw [(islemSonucu_kaide_uc sinir komut.islem birinci ikinci sonuc).mpr kaideUc]
  simp only [Option.some.injEq, Prod.mk.injEq, and_true]
  funext oda
  by_cases ayni : oda = komut.yazilan
  · subst ayni
    simp [durumYaz, yazildi]
  · simp [durumYaz, ayni, degismedi oda ayni]

theorem programCalistir_birlesim (sinir : Nat) (ilk son : List Komut) (durum : Durum) (sonuclar : List Nat) :
    programCalistir sinir (ilk ++ son) durum sonuclar =
      match programCalistir sinir ilk durum sonuclar with
      | some (ara, aranan) => programCalistir sinir son ara aranan
      | none => none := by
  induction ilk generalizing durum sonuclar with
  | nil => simp [programCalistir]
  | cons komut kalan ilerle =>
      simp only [List.cons_append, programCalistir]
      cases komutUygula sinir durum komut with
      | none => simp
      | some sonucCifti =>
          obtain ⟨yeni, sonuc⟩ := sonucCifti
          simp only
          exact ilerle yeni (sonuclar ++ [sonuc])

def durumZaman (vazife : Vazife) (komutlar : List Komut) (zaman : Nat) : Option Durum :=
  match programCalistir vazife.sinir (komutlar.take zaman) (durumBaslangic vazife) [] with
  | some (durum, _) => some durum
  | none => none


theorem sonuclar_uzar (sinir : Nat) (liste : List Komut) (durum sonDurum : Durum) (sonuclar sonSonuclar : List Nat)
    (kosu : programCalistir sinir liste durum sonuclar = some (sonDurum, sonSonuclar)) :
    ∃ ek, sonSonuclar = sonuclar ++ ek ∧ ek.length = liste.length := by
  induction liste generalizing durum sonuclar with
  | nil =>
      simp [programCalistir] at kosu
      obtain ⟨_, esit⟩ := kosu
      exact ⟨[], by simp [esit], rfl⟩
  | cons komut kalan ilerle =>
      unfold programCalistir at kosu
      cases adim : komutUygula sinir durum komut with
      | none => simp [adim] at kosu
      | some cift =>
          obtain ⟨yeni, sonuc⟩ := cift
          simp only [adim] at kosu
          obtain ⟨ek, esit, uzunluk⟩ := ilerle yeni (sonuclar ++ [sonuc]) kosu
          exact ⟨sonuc :: ek, by simp [esit], by simp [uzunluk]⟩

theorem programCalistir_uzunluk (sinir : Nat) (liste : List Komut) (durum sonDurum : Durum) (sonuclar sonSonuclar : List Nat)
    (kosu : programCalistir sinir liste durum sonuclar = some (sonDurum, sonSonuclar)) :
    sonSonuclar.length = sonuclar.length + liste.length := by
  obtain ⟨ek, esit, uzunluk⟩ := sonuclar_uzar sinir liste durum sonDurum sonuclar sonSonuclar kosu
  simp [esit, uzunluk]

theorem take_artir (liste : List Komut) (sira : Nat) (komut : Komut) (var : liste[sira]? = some komut) :
    liste.take (sira + 1) = liste.take sira ++ [komut] := by
  rw [List.take_succ, var]
  rfl

theorem bir_adim_kosu (sinir : Nat) (komut : Komut) (durum : Durum) (sonuclar : List Nat) :
    programCalistir sinir [komut] durum sonuclar =
      match komutUygula sinir durum komut with
      | some (yeni, sonuc) => some (yeni, sonuclar ++ [sonuc])
      | none => none := by
  unfold programCalistir
  cases komutUygula sinir durum komut with
  | none => rfl
  | some cift =>
      obtain ⟨yeni, sonuc⟩ := cift
      rfl


theorem onek_basarili (sinir : Nat) (ilk son : List Komut) (durum : Durum) (sonuclar : List Nat)
    (sonDurum : Durum) (sonSonuclar : List Nat)
    (kosu : programCalistir sinir (ilk ++ son) durum sonuclar = some (sonDurum, sonSonuclar)) :
    ∃ ara aranan, programCalistir sinir ilk durum sonuclar = some (ara, aranan) ∧
      programCalistir sinir son ara aranan = some (sonDurum, sonSonuclar) := by
  rw [programCalistir_birlesim] at kosu
  cases birinci : programCalistir sinir ilk durum sonuclar with
  | none => simp [birinci] at kosu
  | some cift =>
      obtain ⟨ara, aranan⟩ := cift
      simp only [birinci] at kosu
      exact ⟨ara, aranan, rfl, kosu⟩

theorem sonuc_indis (sinir : Nat) (komutlar : List Komut) (baslangicDurumu : Durum)
    (sonDurum : Durum) (sonuclar : List Nat)
    (kosu : programCalistir sinir komutlar baslangicDurumu [] = some (sonDurum, sonuclar))
    (sira : Nat) (kisa : sira < komutlar.length) :
    ∃ onceki sonraki sonuc,
      (∃ aranan, programCalistir sinir (komutlar.take sira) baslangicDurumu [] = some (onceki, aranan)) ∧
      (∃ aranan, programCalistir sinir (komutlar.take (sira + 1)) baslangicDurumu [] = some (sonraki, aranan)) ∧
      komutlar[sira]? = some komutlar[sira] ∧
      komutUygula sinir onceki komutlar[sira] = some (sonraki, sonuc) ∧
      sonuclar[sira]? = some sonuc := by
  have komutVar : komutlar[sira]? = some komutlar[sira] := List.getElem?_eq_getElem kisa
  have kosu2 : programCalistir sinir (komutlar.take (sira + 1) ++ komutlar.drop (sira + 1))
      baslangicDurumu [] = some (sonDurum, sonuclar) := by
    rw [List.take_append_drop]
    exact kosu
  obtain ⟨sonraki, aranan1, birinci, ikinci⟩ := onek_basarili sinir _ _ _ _ _ _ kosu2
  have birinciIlk := birinci
  rw [take_artir komutlar sira _ komutVar] at birinci
  obtain ⟨onceki, aranan0, once, adimKosu⟩ := onek_basarili sinir _ _ _ _ _ _ birinci
  rw [bir_adim_kosu] at adimKosu
  cases uygulama : komutUygula sinir onceki komutlar[sira] with
  | none => simp [uygulama] at adimKosu
  | some cift =>
      obtain ⟨yeni, sonuc⟩ := cift
      simp only [uygulama, Option.some.injEq, Prod.mk.injEq] at adimKosu
      obtain ⟨yeniEsit, listeEsit⟩ := adimKosu
      subst yeniEsit
      subst listeEsit
      refine ⟨onceki, yeni, sonuc, ⟨aranan0, once⟩, ⟨_, birinciIlk⟩, komutVar, uygulama, ?_⟩
      obtain ⟨ek, esit, _⟩ := sonuclar_uzar sinir _ _ _ _ _ ikinci
      have uzunluk0 := programCalistir_uzunluk sinir _ _ _ _ _ once
      simp only [List.length_nil, List.length_take, Nat.zero_add] at uzunluk0
      have uzunluk1 := programCalistir_uzunluk sinir _ _ _ _ _ birinciIlk
      simp only [List.length_nil, List.length_take, Nat.zero_add] at uzunluk1
      rw [esit]
      have eksiltme : (aranan0 ++ [sonuc]).length = sira + 1 := by
        simp only [List.length_append, List.length_singleton]
        omega
      rw [List.getElem?_append_left (by omega)]
      rw [List.getElem?_append_right (by omega)]
      have sifir : sira - aranan0.length = 0 := by omega
      rw [sifir]
      rfl

def SonucuVar (vazife : Vazife) (komutlar : List Komut) (sayi : Nat) : Prop :=
  ∃ zaman, zaman < komutlar.length ∧ ∃ sonraki komut,
    durumZaman vazife komutlar (zaman + 1) = some sonraki ∧ komutlar[zaman]? = some komut ∧
    sonraki komut.yazilan = some sayi

def AltiKaide (vazife : Vazife) (komutlar : List Komut) : Prop :=
  vazifeGecerli vazife = true ∧
  durumZaman vazife komutlar 0 = some (durumBaslangic vazife) ∧
  (∀ zaman, zaman < komutlar.length → ∃ onceki sonraki komut,
      durumZaman vazife komutlar zaman = some onceki ∧
      durumZaman vazife komutlar (zaman + 1) = some sonraki ∧
      komutlar[zaman]? = some komut ∧
      AdimKaidesi vazife.sinir onceki sonraki komut) ∧
  (∀ istenen, istenen ∈ vazife.hedef → istenen ∈ vazife.baslangic ∨ SonucuVar vazife komutlar istenen) ∧
  komutlar.length ≤ 4096


theorem gecerli_ise_alti_kaide (vazife : Vazife) (komutlar : List Komut) :
    gecerliCozum vazife komutlar = true ↔ AltiKaide vazife komutlar := by
  constructor
  · intro gecerli
    unfold gecerliCozum at gecerli
    simp only [Bool.and_eq_true, decide_eq_true_eq] at gecerli
    obtain ⟨⟨vazifeTamam, uzunlukTamam⟩, icerik⟩ := gecerli
    cases kosuDeger : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] with
    | none => simp [gecmis, turetilenCozum, kosuDeger] at icerik
    | some cift =>
        obtain ⟨sonDurum, sonuclar⟩ := cift
        have hepsi : vazife.hedef.all (fun istenen => (vazife.baslangic ++ sonuclar).contains istenen) = true := by
          simpa [gecmis, turetilenCozum, kosuDeger] using icerik
        refine ⟨vazifeTamam, ?_, ?_, ?_, uzunlukTamam⟩
        · simp [durumZaman, programCalistir]
        · intro zaman kisa
          obtain ⟨onceki, sonraki, sonuc, ⟨ilkAranan, once⟩, ⟨sonAranan, sonra⟩, komutVar, uygulama, _⟩ :=
            sonuc_indis vazife.sinir komutlar (durumBaslangic vazife) sonDurum sonuclar kosuDeger zaman kisa
          exact ⟨onceki, sonraki, komutlar[zaman], by simp [durumZaman, once], by simp [durumZaman, sonra],
            komutVar, (komutUygula_kaideleri_saglar _ _ _ _ _ uygulama).1⟩
        · intro istenen uye
          have bulundu := List.all_eq_true.mp hepsi istenen uye
          simp only [List.contains_iff_mem, List.mem_append, decide_eq_true_eq] at bulundu
          rcases bulundu with baslangicta | sonuclarda
          · exact Or.inl baslangicta
          · right
            obtain ⟨sira, siraDeger⟩ := List.mem_iff_getElem?.mp sonuclarda
            have uzunluk := programCalistir_uzunluk _ _ _ _ _ _ kosuDeger
            have siraKisa : sira < komutlar.length := by
              have ic : sira < sonuclar.length := by
                cases Nat.lt_or_ge sira sonuclar.length with
                | inl menfi => exact menfi
                | inr buyuk =>
                    rw [List.getElem?_eq_none buyuk] at siraDeger
                    cases siraDeger
              simp at uzunluk
              omega
            obtain ⟨onceki, sonraki, sonuc, _, ⟨sonAranan, sonra⟩, komutVar, uygulama, sonucVar⟩ :=
              sonuc_indis vazife.sinir komutlar (durumBaslangic vazife) sonDurum sonuclar kosuDeger sira siraKisa
            have ayni : sonuc = istenen := by
              rw [sonucVar] at siraDeger
              exact Option.some.inj siraDeger
            refine ⟨sira, siraKisa, sonraki, komutlar[sira], by simp [durumZaman, sonra], komutVar, ?_⟩
            rw [ayni] at uygulama
            have yazildi := (komutUygula_kaideleri_saglar _ _ _ _ _ uygulama).2
            simpa [ayni] using (ayni ▸ yazildi)
  · rintro ⟨vazifeTamam, birinciDurum, adimlar, hedefler, uzunlukTamam⟩
    have insa : ∀ sayi, sayi ≤ komutlar.length → ∃ durum sonuclar,
        programCalistir vazife.sinir (komutlar.take sayi) (durumBaslangic vazife) [] = some (durum, sonuclar) := by
      intro sayi
      induction sayi with
      | zero => intro _; exact ⟨durumBaslangic vazife, [], by simp [programCalistir]⟩
      | succ onceki ilerle =>
          intro ust
          obtain ⟨durum, sonuclar, kosu⟩ := ilerle (by omega)
          obtain ⟨oncekiDurum, sonrakiDurum, komut, onc, _, komutVar, kaide⟩ := adimlar onceki (by omega)
          have esit : oncekiDurum = durum := by
            simp only [durumZaman, kosu] at onc
            exact (Option.some.inj onc).symm
          subst esit
          obtain ⟨sonuc, uygulama⟩ := kaideleri_saglayan_komut_uygulanir _ _ _ _ kaide
          refine ⟨sonrakiDurum, sonuclar ++ [sonuc], ?_⟩
          rw [take_artir komutlar onceki komut komutVar, programCalistir_birlesim, kosu]
          simp only
          rw [bir_adim_kosu, uygulama]
    obtain ⟨sonDurum, sonuclar, kosu⟩ := insa komutlar.length (Nat.le_refl _)
    rw [List.take_length] at kosu
    unfold gecerliCozum
    simp only [Bool.and_eq_true, decide_eq_true_eq]
    refine ⟨⟨vazifeTamam, uzunlukTamam⟩, ?_⟩
    simp only [gecmis, turetilenCozum, kosu]
    apply List.all_eq_true.mpr
    intro istenen uye
    simp only [List.contains_iff_mem, List.mem_append, decide_eq_true_eq]
    rcases hedefler istenen uye with baslangicta | ⟨zaman, kisa, sonraki, komut, sonra, komutVar, yazildi⟩
    · exact Or.inl baslangicta
    · right
      obtain ⟨onceki, sonrakiDurum, sonuc, _, ⟨sonAranan, sonraKosu⟩, komutVar2, uygulama, sonucVar⟩ :=
        sonuc_indis vazife.sinir komutlar (durumBaslangic vazife) sonDurum sonuclar kosu zaman kisa
      have esitDurum : sonraki = sonrakiDurum := by
        simp only [durumZaman, sonraKosu] at sonra
        exact (Option.some.inj sonra).symm
      subst esitDurum
      have komutEsit : komut = komutlar[zaman] := by
        rw [komutVar] at komutVar2
        exact Option.some.inj komutVar2
      subst komutEsit
      have yazildi2 := (komutUygula_kaideleri_saglar _ _ _ _ _ uygulama).2
      rw [yazildi] at yazildi2
      have ayni : istenen = sonuc := Option.some.inj yazildi2
      rw [ayni]
      exact List.mem_iff_getElem?.mpr ⟨zaman, sonucVar⟩


inductive Ulasilir (sinir : Nat) (hedef : List Nat) : Nat → List Nat → Prop where
  | tamam (kalan : Nat) (gecmisListe : List Nat) :
      (∀ istenen, istenen ∈ hedef → istenen ∈ gecmisListe) → Ulasilir sinir hedef kalan gecmisListe
  | adim (kalan : Nat) (gecmisListe : List Nat) (islem : Islem) (birinci ikinci sonuc : Nat) :
      birinci ∈ gecmisListe → ikinci ∈ gecmisListe →
      islemSonucu sinir islem birinci ikinci = some sonuc →
      Ulasilir sinir hedef kalan (gecmisListe ++ [sonuc]) →
      Ulasilir sinir hedef (kalan + 1) gecmisListe

theorem ulasilir_artar (sinir : Nat) (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    Ulasilir sinir hedef (kalan + 1) gecmisListe := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik => exact Ulasilir.tamam _ _ tamamlik
  | adim kalanSayi liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      exact Ulasilir.adim _ _ islem birinci ikinci sonuc bir iki hesap ilerle

theorem kosu_oteleme (sinir : Nat) (liste : List Komut) (durum : Durum) (onek : List Nat) :
    programCalistir sinir liste durum onek =
      (programCalistir sinir liste durum []).map (fun cift => (cift.1, onek ++ cift.2)) := by
  induction liste generalizing durum onek with
  | nil => simp [programCalistir]
  | cons komut kalan ilerle =>
      unfold programCalistir
      cases komutUygula sinir durum komut with
      | none => simp
      | some cift =>
          obtain ⟨yeni, sonuc⟩ := cift
          simp only
          rw [ilerle yeni (onek ++ [sonuc]), ilerle yeni ([] ++ [sonuc])]
          cases programCalistir sinir kalan yeni [] with
          | none => simp
          | some bitis => simp

def DegerDegismezi (durum : Durum) (gecmisListe : List Nat) : Prop :=
  ∀ oda sayi, durum oda = some sayi → sayi ∈ gecmisListe

theorem oda_cozumu_ulasilir (sinir : Nat) (hedef : List Nat) :
    ∀ (komutlar : List Komut) (durum sonDurum : Durum) (ek : List Nat) (gecmisListe : List Nat),
      DegerDegismezi durum gecmisListe →
      programCalistir sinir komutlar durum [] = some (sonDurum, ek) →
      (∀ istenen, istenen ∈ hedef → istenen ∈ gecmisListe ∨ istenen ∈ ek) →
      Ulasilir sinir hedef komutlar.length gecmisListe := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro durum sonDurum ek gecmisListe _ kosu tamamlik
      simp [programCalistir] at kosu
      obtain ⟨_, ekBos⟩ := kosu
      subst ekBos
      refine Ulasilir.tamam _ _ ?_
      intro istenen uye
      rcases tamamlik istenen uye with var | yok
      · exact var
      · cases yok
  | cons komut kalan ilerle =>
      intro durum sonDurum ek gecmisListe degismez kosu tamamlik
      unfold programCalistir at kosu
      cases adim : komutUygula sinir durum komut with
      | none => simp [adim] at kosu
      | some cift =>
          obtain ⟨yeni, sonuc⟩ := cift
          simp only [adim] at kosu
          rw [kosu_oteleme] at kosu
          cases altKosu : programCalistir sinir kalan yeni [] with
          | none => simp [altKosu] at kosu
          | some altCift =>
              obtain ⟨altDurum, altEk⟩ := altCift
              simp only [altKosu, Option.map_some, Option.some.injEq, Prod.mk.injEq] at kosu
              obtain ⟨durumEsit, ekEsit⟩ := kosu
              have kaide := (komutUygula_kaideleri_saglar _ _ _ _ _ adim)
              obtain ⟨birinci, ikinci, hesap, bir, iki, kaideUc, yaz1, degismedi⟩ := kaide.1
              have hesapDegeri := (islemSonucu_kaide_uc sinir komut.islem birinci ikinci hesap).mpr kaideUc
              have sonucEsit : hesap = sonuc := by
                have yaz2 := kaide.2
                rw [yaz1] at yaz2
                exact Option.some.inj yaz2
              subst sonucEsit
              refine Ulasilir.adim _ _ komut.islem birinci ikinci hesap
                (degismez _ _ bir) (degismez _ _ iki) hesapDegeri ?_
              refine ilerle yeni altDurum altEk (gecmisListe ++ [hesap]) ?_ altKosu ?_
              · intro oda sayi var
                by_cases ayni : oda = komut.yazilan
                · subst ayni
                  rw [yaz1] at var
                  have esit := Option.some.inj var
                  rw [← esit]
                  simp
                · rw [degismedi oda ayni] at var
                  exact List.mem_append_left _ (degismez _ _ var)
              · intro istenen uye
                rcases tamamlik istenen uye with var | yok
                · exact Or.inl (List.mem_append_left _ var)
                · rw [← ekEsit] at yok
                  rcases List.mem_append.mp yok with ilkKisim | geri
                  · have esit : istenen = hesap := by simpa using ilkKisim
                    rw [esit]
                    exact Or.inl (by simp)
                  · exact Or.inr geri


theorem ulasilir_oda_cozumu (sinir : Nat) (hedef : List Nat) (kalan : Nat) (gecmisListe : List Nat)
    (ulasim : Ulasilir sinir hedef kalan gecmisListe) :
    ∀ (durum : Durum),
      (∀ sira (kisa : sira < gecmisListe.length) (odaKisa : sira < 48),
          durum ⟨sira, odaKisa⟩ = some gecmisListe[sira]) →
      gecmisListe.length + kalan ≤ 48 →
      ∃ komutlar sonDurum ek, komutlar.length ≤ kalan ∧
        programCalistir sinir komutlar durum [] = some (sonDurum, ek) ∧
        ∀ istenen, istenen ∈ hedef → istenen ∈ gecmisListe ∨ istenen ∈ ek := by
  induction ulasim with
  | tamam kalanSayi liste tamamlik =>
      intro durum _ _
      refine ⟨[], durum, [], by simp, by simp [programCalistir], ?_⟩
      intro istenen uye
      exact Or.inl (tamamlik istenen uye)
  | adim kalanSayi liste islem birinci ikinci sonuc bir iki hesap _ ilerle =>
      intro durum degismez genislik
      obtain ⟨birinciSira, birinciKisa, birinciEsit⟩ := List.mem_iff_getElem.mp bir
      obtain ⟨ikinciSira, ikinciKisa, ikinciEsit⟩ := List.mem_iff_getElem.mp iki
      have birinciOda : birinciSira < 48 := by omega
      have ikinciOda : ikinciSira < 48 := by omega
      have yazilanOda : liste.length < 48 := by omega
      let komut : Komut :=
        { islem := islem, kaynak1 := ⟨birinciSira, birinciOda⟩, kaynak2 := ⟨ikinciSira, ikinciOda⟩,
          yazilan := ⟨liste.length, yazilanOda⟩ }
      have birinciDolu : durum komut.kaynak1 = some birinci := by
        have ilk := degismez birinciSira birinciKisa birinciOda
        rw [birinciEsit] at ilk
        exact ilk
      have ikinciDolu : durum komut.kaynak2 = some ikinci := by
        have ilk := degismez ikinciSira ikinciKisa ikinciOda
        rw [ikinciEsit] at ilk
        exact ilk
      have uygulama : komutUygula sinir durum komut = some (durumYaz durum komut.yazilan sonuc, sonuc) := by
        unfold komutUygula
        rw [birinciDolu, ikinciDolu]
        simp only
        rw [hesap]
      have yeniDegismez : ∀ sira (kisa : sira < (liste ++ [sonuc]).length) (odaKisa : sira < 48),
          durumYaz durum komut.yazilan sonuc ⟨sira, odaKisa⟩ = some (liste ++ [sonuc])[sira] := by
        intro sira kisa odaKisa
        by_cases eski : sira < liste.length
        · have fark : (⟨sira, odaKisa⟩ : Oda) ≠ komut.yazilan := by
            intro esit
            have deger := congrArg Fin.val esit
            simp [komut] at deger
            omega
          simp only [durumYaz, fark, if_false]
          rw [degismez sira eski odaKisa]
          simp [List.getElem_append_left eski]
        · have esit : sira = liste.length := by
            simp only [List.length_append, List.length_singleton] at kisa
            omega
          subst esit
          simp [durumYaz, komut]
      obtain ⟨komutlar, sonDurum, ek, uzunluk, kosu, tamamlik⟩ :=
        ilerle (durumYaz durum komut.yazilan sonuc) yeniDegismez (by simp; omega)
      refine ⟨komut :: komutlar, sonDurum, sonuc :: ek, by simp; omega, ?_, ?_⟩
      · unfold programCalistir
        rw [uygulama]
        simp only
        rw [kosu_oteleme, kosu]
        simp
      · intro istenen uye
        rcases tamamlik istenen uye with var | yok
        · rcases List.mem_append.mp var with eski | yeni
          · exact Or.inl eski
          · have esit : istenen = sonuc := by simpa using yeni
            exact Or.inr (by simp [esit])
        · exact Or.inr (by simp [yok])


def adaylar (sinir : Nat) (gecmisListe : List Nat) : List Nat :=
  gecmisListe.flatMap (fun birinci =>
    gecmisListe.flatMap (fun ikinci =>
      [Islem.topla, Islem.cikar, Islem.carp, Islem.bol].filterMap
        (fun islem => islemSonucu sinir islem birinci ikinci)))

def hedefTamam (hedef gecmisListe : List Nat) : Bool :=
  hedef.all (fun istenen => gecmisListe.contains istenen)

def ara (sinir : Nat) (hedef : List Nat) : Nat → List Nat → Bool
  | 0, gecmisListe => hedefTamam hedef gecmisListe
  | kalan + 1, gecmisListe =>
      hedefTamam hedef gecmisListe ||
        (adaylar sinir gecmisListe).any (fun sonuc => ara sinir hedef kalan (gecmisListe ++ [sonuc]))

theorem hedefTamam_iff (hedef gecmisListe : List Nat) :
    hedefTamam hedef gecmisListe = true ↔ ∀ istenen, istenen ∈ hedef → istenen ∈ gecmisListe := by
  unfold hedefTamam
  rw [List.all_eq_true]
  simp [List.contains_iff_mem]

theorem adaylar_iff (sinir : Nat) (gecmisListe : List Nat) (sonuc : Nat) :
    sonuc ∈ adaylar sinir gecmisListe ↔
      ∃ birinci ikinci islem, birinci ∈ gecmisListe ∧ ikinci ∈ gecmisListe ∧
        islemSonucu sinir islem birinci ikinci = some sonuc := by
  unfold adaylar
  simp only [List.mem_flatMap, List.mem_filterMap]
  constructor
  · rintro ⟨birinci, bir, ikinci, iki, islem, islemUye, hesap⟩
    refine ⟨birinci, ikinci, islem, bir, iki, hesap⟩
  · rintro ⟨birinci, ikinci, islem, bir, iki, hesap⟩
    refine ⟨birinci, bir, ikinci, iki, islem, ?_, hesap⟩
    cases islem <;> simp

theorem ara_iff (sinir : Nat) (hedef : List Nat) (kalan : Nat) :
    ∀ gecmisListe, ara sinir hedef kalan gecmisListe = true ↔ Ulasilir sinir hedef kalan gecmisListe := by
  induction kalan with
  | zero =>
      intro gecmisListe
      simp only [ara]
      rw [hedefTamam_iff]
      constructor
      · intro tamamlik
        exact Ulasilir.tamam _ _ tamamlik
      · intro ulasim
        cases ulasim with
        | tamam _ _ tamamlik => exact tamamlik
  | succ onceki ilerle =>
      intro gecmisListe
      simp only [ara, Bool.or_eq_true, List.any_eq_true]
      rw [hedefTamam_iff]
      constructor
      · rintro (tamamlik | ⟨sonuc, uye, bulundu⟩)
        · exact Ulasilir.tamam _ _ tamamlik
        · obtain ⟨birinci, ikinci, islem, bir, iki, hesap⟩ := (adaylar_iff _ _ _).mp uye
          exact Ulasilir.adim _ _ islem birinci ikinci sonuc bir iki hesap
            ((ilerle _).mp bulundu)
      · intro ulasim
        cases ulasim with
        | tamam _ _ tamamlik => exact Or.inl tamamlik
        | adim _ _ islem birinci ikinci sonuc bir iki hesap alt =>
            exact Or.inr ⟨sonuc, (adaylar_iff _ _ _).mpr ⟨birinci, ikinci, islem, bir, iki, hesap⟩,
              (ilerle _).mpr alt⟩

def EnAzSure (vazife : Vazife) (sure : Nat) : Prop :=
  (∃ komutlar, komutlar.length = sure ∧ gecerliCozum vazife komutlar = true) ∧
  ∀ komutlar, gecerliCozum vazife komutlar = true → sure ≤ komutlar.length

theorem gecerli_kosusu (vazife : Vazife) (komutlar : List Komut)
    (gecerli : gecerliCozum vazife komutlar = true) :
    ∃ sonDurum ek, vazifeGecerli vazife = true ∧ komutlar.length ≤ 4096 ∧
      programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek) ∧
      ∀ istenen, istenen ∈ vazife.hedef → istenen ∈ vazife.baslangic ∨ istenen ∈ ek := by
  unfold gecerliCozum at gecerli
  simp only [Bool.and_eq_true, decide_eq_true_eq] at gecerli
  obtain ⟨⟨vazifeTamam, uzunlukTamam⟩, icerik⟩ := gecerli
  cases kosuDeger : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] with
  | none => simp [gecmis, turetilenCozum, kosuDeger] at icerik
  | some cift =>
      obtain ⟨sonDurum, sonuclar⟩ := cift
      refine ⟨sonDurum, sonuclar, vazifeTamam, uzunlukTamam, rfl, ?_⟩
      have hepsi : vazife.hedef.all (fun istenen => (vazife.baslangic ++ sonuclar).contains istenen) = true := by
        simpa [gecmis, turetilenCozum, kosuDeger] using icerik
      intro istenen uye
      have bulundu := List.all_eq_true.mp hepsi istenen uye
      simpa [List.contains_iff_mem, List.mem_append] using bulundu

theorem kosudan_gecerli (vazife : Vazife) (komutlar : List Komut) (sonDurum : Durum) (ek : List Nat)
    (vazifeTamam : vazifeGecerli vazife = true) (uzunlukTamam : komutlar.length ≤ 4096)
    (kosu : programCalistir vazife.sinir komutlar (durumBaslangic vazife) [] = some (sonDurum, ek))
    (kapsama : ∀ istenen, istenen ∈ vazife.hedef → istenen ∈ vazife.baslangic ∨ istenen ∈ ek) :
    gecerliCozum vazife komutlar = true := by
  unfold gecerliCozum
  simp only [Bool.and_eq_true, decide_eq_true_eq]
  refine ⟨⟨vazifeTamam, uzunlukTamam⟩, ?_⟩
  simp only [gecmis, turetilenCozum, kosu]
  apply List.all_eq_true.mpr
  intro istenen uye
  simp only [List.contains_iff_mem, List.mem_append]
  simpa using kapsama istenen uye

theorem baslangic_degismezi (vazife : Vazife) :
    DegerDegismezi (durumBaslangic vazife) vazife.baslangic := by
  intro oda sayi var
  unfold durumBaslangic at var
  exact List.mem_of_getElem? var

theorem oda_eleme_gerek (vazife : Vazife) (komutlar : List Komut)
    (gecerli : gecerliCozum vazife komutlar = true) :
    Ulasilir vazife.sinir vazife.hedef komutlar.length vazife.baslangic := by
  obtain ⟨sonDurum, ek, _, _, kosu, kapsama⟩ := gecerli_kosusu vazife komutlar gecerli
  exact oda_cozumu_ulasilir vazife.sinir vazife.hedef komutlar (durumBaslangic vazife) sonDurum ek
    vazife.baslangic (baslangic_degismezi vazife) kosu kapsama

theorem oda_eleme_yeter (vazife : Vazife) (kalan : Nat)
    (vazifeTamam : vazifeGecerli vazife = true)
    (ulasim : Ulasilir vazife.sinir vazife.hedef kalan vazife.baslangic)
    (sigar : vazife.baslangic.length + kalan ≤ 48) (sinirli : kalan ≤ 4096) :
    ∃ komutlar, komutlar.length ≤ kalan ∧ gecerliCozum vazife komutlar = true := by
  have ilkDegismez : ∀ sira (kisa : sira < vazife.baslangic.length) (odaKisa : sira < 48),
      durumBaslangic vazife ⟨sira, odaKisa⟩ = some vazife.baslangic[sira] := by
    intro sira kisa odaKisa
    unfold durumBaslangic
    exact List.getElem?_eq_getElem kisa
  obtain ⟨komutlar, sonDurum, ek, uzunluk, kosu, kapsama⟩ :=
    ulasilir_oda_cozumu vazife.sinir vazife.hedef kalan vazife.baslangic ulasim
      (durumBaslangic vazife) ilkDegismez sigar
  exact ⟨komutlar, uzunluk, kosudan_gecerli vazife komutlar sonDurum ek vazifeTamam
    (by omega) kosu kapsama⟩

theorem en_az_sure_denetimi (vazife : Vazife) (sure : Nat)
    (vazifeTamam : vazifeGecerli vazife = true)
    (sigar : vazife.baslangic.length + sure ≤ 48) (sinirli : sure ≤ 4096)
    (varlik : ara vazife.sinir vazife.hedef sure vazife.baslangic = true)
    (eksiklik : ∀ kisa, kisa < sure → ara vazife.sinir vazife.hedef kisa vazife.baslangic = false) :
    EnAzSure vazife sure := by
  have alt : ∀ komutlar, gecerliCozum vazife komutlar = true → sure ≤ komutlar.length := by
    intro komutlar gecerli
    by_cases kisaMi : komutlar.length < sure
    · have ulasim := oda_eleme_gerek vazife komutlar gecerli
      have dogru := (ara_iff _ _ _ _).mpr ulasim
      rw [eksiklik _ kisaMi] at dogru
      cases dogru
    · omega
  obtain ⟨komutlar, uzunluk, gecerli⟩ :=
    oda_eleme_yeter vazife sure vazifeTamam ((ara_iff _ _ _ _).mp varlik) sigar sinirli
  refine ⟨⟨komutlar, ?_, gecerli⟩, alt⟩
  have taban := alt komutlar gecerli
  omega


def enAzSureBul (sinir : Nat) (hedef baslangic : List Nat) (enFazla : Nat) : Option Nat :=
  (List.range (enFazla + 1)).find? (fun sure => ara sinir hedef sure baslangic)


def enBuyukRakam (taban : Nat) : Nat := taban / 2

def dengeliRakamlar (taban : Nat) (uygun : 2 ≤ taban) : Nat → List Int
  | 0 => []
  | sayi + 1 =>
      if (sayi + 1) % taban ≤ enBuyukRakam taban then
        (((sayi + 1) % taban : Nat) : Int) :: dengeliRakamlar taban uygun ((sayi + 1) / taban)
      else
        ((((sayi + 1) % taban : Nat) : Int) - (taban : Int)) :: dengeliRakamlar taban uygun ((sayi + 1) / taban + 1)
termination_by sayi => sayi
decreasing_by
  · simp_wf
    exact Nat.div_lt_self (by omega) (by omega)
  · simp_wf
    rename_i kosul
    have bolme := Nat.div_add_mod (sayi + 1) taban
    have kalanSinir := Nat.mod_lt (sayi + 1) (by omega : taban > 0)
    unfold enBuyukRakam at kosul
    have ucTaban : 3 ≤ taban := by omega
    have carpim : 3 * ((sayi + 1) / taban) ≤ taban * ((sayi + 1) / taban) :=
      Nat.mul_le_mul_right _ ucTaban
    omega


def rakamlarDegeri (taban : Nat) : List Int → Int
  | [] => 0
  | rakam :: kalan => rakam + (taban : Int) * rakamlarDegeri taban kalan

theorem dengeli_acilim_varligi (taban : Nat) (uygun : 2 ≤ taban) (sayi : Nat) :
    rakamlarDegeri taban (dengeliRakamlar taban uygun sayi) = (sayi : Int) ∧
    ∀ rakam, rakam ∈ dengeliRakamlar taban uygun sayi →
      -(((taban - 1) / 2 : Nat) : Int) ≤ rakam ∧ rakam ≤ ((taban / 2 : Nat) : Int) := by
  induction sayi using Nat.strongRecOn with
  | _ sayi ilerle =>
      cases sayi with
      | zero => simp [dengeliRakamlar, rakamlarDegeri]
      | succ onceki =>
          have bolme := Nat.div_add_mod (onceki + 1) taban
          have kalanSinir := Nat.mod_lt (onceki + 1) (by omega : taban > 0)
          rw [dengeliRakamlar]
          by_cases kosul : (onceki + 1) % taban ≤ enBuyukRakam taban
          · rw [if_pos kosul]
            have kucuk : (onceki + 1) / taban < onceki + 1 := Nat.div_lt_self (by omega) (by omega)
            obtain ⟨deger, sinirlar⟩ := ilerle _ kucuk
            refine ⟨?_, ?_⟩
            · simp only [rakamlarDegeri]
              rw [deger]
              have bolmeInt : ((taban * ((onceki + 1) / taban) + (onceki + 1) % taban : Nat) : Int)
                  = ((onceki + 1 : Nat) : Int) := by rw [bolme]
              push_cast at bolmeInt ⊢
              first | (rw [Int.add_comm]; exact bolmeInt) | (simp only [Int.mul_add, Int.mul_one]; omega)
            · intro rakam uye
              simp only [List.mem_cons] at uye
              rcases uye with ilk | geri
              · subst ilk
                unfold enBuyukRakam at kosul
                constructor <;> omega
              · exact sinirlar rakam geri
          · rw [if_neg kosul]
            unfold enBuyukRakam at kosul
            have ucTaban : 3 ≤ taban := by omega
            have carpim : 3 * ((onceki + 1) / taban) ≤ taban * ((onceki + 1) / taban) :=
              Nat.mul_le_mul_right _ ucTaban
            have kucuk : (onceki + 1) / taban + 1 < onceki + 1 := by omega
            obtain ⟨deger, sinirlar⟩ := ilerle _ kucuk
            refine ⟨?_, ?_⟩
            · simp only [rakamlarDegeri]
              rw [deger]
              have bolmeInt : ((taban * ((onceki + 1) / taban) + (onceki + 1) % taban : Nat) : Int)
                  = ((onceki + 1 : Nat) : Int) := by rw [bolme]
              push_cast at bolmeInt ⊢
              first | (rw [Int.add_comm]; exact bolmeInt) | (simp only [Int.mul_add, Int.mul_one]; omega)
            · intro rakam uye
              simp only [List.mem_cons] at uye
              rcases uye with ilk | geri
              · subst ilk
                constructor <;> omega
              · exact sinirlar rakam geri


def anahtarKaidesi (anahtar : Int) : Prop :=
  anahtar * anahtar - anahtar = 0

theorem anahtar_ikilidir (anahtar : Int) : anahtarKaidesi anahtar ↔ anahtar = 0 ∨ anahtar = 1 := by
  unfold anahtarKaidesi
  constructor
  · intro esitlik
    have carpan : anahtar * (anahtar - 1) = 0 := by
      rw [Int.mul_sub, Int.mul_one]
      exact esitlik
    rcases Int.mul_eq_zero.mp carpan with sifir | bir
    · exact Or.inl sifir
    · exact Or.inr (by omega)
  · rintro (sifir | bir)
    · subst sifir
      decide
    · subst bir
      decide

def toplaTerimi (sonuc birinci ikinci : Int) : Int := sonuc - birinci - ikinci

def cikarTerimi (sonuc birinci ikinci : Int) : Int := sonuc + ikinci - birinci

def carpTerimi (sonuc birinci ikinci : Int) : Int := sonuc - birinci * ikinci

def bolTerimi (sonuc birinci ikinci : Int) : Int := sonuc * ikinci - birinci

def islemTerimi : Islem → Int → Int → Int → Int
  | .topla => toplaTerimi
  | .cikar => cikarTerimi
  | .carp => carpTerimi
  | .bol => bolTerimi

def islemDenklemi (topla cikar carp bol sonuc birinci ikinci : Int) : Int :=
  topla * toplaTerimi sonuc birinci ikinci + cikar * cikarTerimi sonuc birinci ikinci
    + carp * carpTerimi sonuc birinci ikinci + bol * bolTerimi sonuc birinci ikinci

def islemAnahtarlari : Islem → Int × Int × Int × Int
  | .topla => (1, 0, 0, 0)
  | .cikar => (0, 1, 0, 0)
  | .carp => (0, 0, 1, 0)
  | .bol => (0, 0, 0, 1)

theorem islem_denklemi_secilen_terimdir (islem : Islem) (sonuc birinci ikinci : Int) :
    islemDenklemi (islemAnahtarlari islem).1 (islemAnahtarlari islem).2.1
      (islemAnahtarlari islem).2.2.1 (islemAnahtarlari islem).2.2.2 sonuc birinci ikinci
      = islemTerimi islem sonuc birinci ikinci := by
  cases islem <;> simp [islemDenklemi, islemAnahtarlari, islemTerimi]

theorem terim_sifir_ise_islem_dogru (sonuc birinci ikinci : Int) :
    (toplaTerimi sonuc birinci ikinci = 0 ↔ sonuc = birinci + ikinci) ∧
    (cikarTerimi sonuc birinci ikinci = 0 ↔ sonuc = birinci - ikinci) ∧
    (carpTerimi sonuc birinci ikinci = 0 ↔ sonuc = birinci * ikinci) ∧
    (bolTerimi sonuc birinci ikinci = 0 ↔ sonuc * ikinci = birinci) := by
  unfold toplaTerimi cikarTerimi carpTerimi bolTerimi
  refine ⟨?_, ?_, ?_, ?_⟩ <;> constructor <;> intro esitlik <;> omega

theorem kucuk_misal_terimleri :
    toplaTerimi 4 2 2 = 0 ∧ cikarTerimi 4 2 2 = 4 ∧ carpTerimi 4 2 2 = 0 ∧ bolTerimi 4 2 2 = 6 := by
  decide

def anahtarToplamiBir (topla cikar carp bol : Int) : Prop :=
  topla + cikar + carp + bol = 1

def geometrikToplam (taban : Nat) : Nat → Nat
  | 0 => 1
  | kuvvet + 1 => geometrikToplam taban kuvvet + taban ^ (kuvvet + 1)

theorem geometrik_ozdeslik (eksiBir kuvvet : Nat) :
    eksiBir * geometrikToplam (eksiBir + 1) kuvvet + 1 = (eksiBir + 1) ^ (kuvvet + 1) := by
  induction kuvvet with
  | zero => simp [geometrikToplam]
  | succ onceki ilerle =>
      simp only [geometrikToplam]
      have kuvvetEsit : (eksiBir + 1) ^ (onceki + 1 + 1) = (eksiBir + 1) ^ (onceki + 1) * (eksiBir + 1) :=
        Nat.pow_succ (eksiBir + 1) (onceki + 1)
      rw [kuvvetEsit]
      generalize (eksiBir + 1) ^ (onceki + 1) = ust at ilerle ⊢
      generalize geometrikToplam (eksiBir + 1) onceki = toplam at ilerle ⊢
      rw [Nat.mul_add, Nat.mul_succ, Nat.mul_comm eksiBir ust]
      omega

theorem tekrarli_basamak_kestirmesi_misali :
    geometrikToplam 4 7 = 21845 ∧ 21845 * 3 = 4 ^ 8 - 1 := by
  decide


def sicramaMi : Islem → Bool
  | .carp => true
  | .bol => true
  | _ => false

def dogrusalMi (islem : Islem) : Bool := !sicramaMi islem

structure UretimAgi where
  baslangicSayisi : Nat
  baglar : List (Islem × Nat × Nat)

def katmanlariHesapla : List (Islem × Nat × Nat) → List Nat → List Nat
  | [], liste => liste
  | (islem, birinciAta, ikinciAta) :: kalan, liste =>
      katmanlariHesapla kalan
        (liste ++ [Nat.max (liste.getD birinciAta 0) (liste.getD ikinciAta 0)
          + (if sicramaMi islem then 1 else 0)])

def UretimAgi.katmanlar (ag : UretimAgi) : List Nat :=
  katmanlariHesapla ag.baglar (List.replicate ag.baslangicSayisi 0)

def UretimAgi.uretimKatmanlari (ag : UretimAgi) : List Nat :=
  (ag.katmanlar).drop ag.baslangicSayisi

def UretimAgi.enUst (ag : UretimAgi) : Nat :=
  ag.katmanlar.foldl Nat.max 0

def UretimAgi.sicramaSayisi (ag : UretimAgi) : Nat :=
  (ag.baglar.filter (fun bag => sicramaMi bag.1)).length

def UretimAgi.dogrusalSayisi (ag : UretimAgi) : Nat :=
  (ag.baglar.filter (fun bag => dogrusalMi bag.1)).length

theorem filtre_ayrisimi (liste : List (Islem × Nat × Nat)) (kosul : Islem × Nat × Nat → Bool) :
    (liste.filter kosul).length + (liste.filter (fun eleman => !kosul eleman)).length = liste.length := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      by_cases durum : kosul bas = true
      · simp [List.filter_cons, durum]
        omega
      · have yanlis : kosul bas = false := by simpa using durum
        simp [List.filter_cons, yanlis]
        omega

theorem katman_dort_sure_ayrisimi (ag : UretimAgi) :
    ag.baglar.length = ag.sicramaSayisi + ag.dogrusalSayisi := by
  unfold UretimAgi.sicramaSayisi UretimAgi.dogrusalSayisi dogrusalMi
  exact (filtre_ayrisimi ag.baglar (fun bag => sicramaMi bag.1)).symm

def ortakBolenListesi (liste : List Nat) : Nat := liste.foldl Nat.gcd 0

theorem ortak_bolen_her_elemani_boler (liste : List Nat) (eleman : Nat) (uye : eleman ∈ liste) :
    ortakBolenListesi liste ∣ eleman := by
  unfold ortakBolenListesi
  suffices genel : ∀ (ilk : Nat) (kalan : List Nat), eleman ∈ kalan →
      kalan.foldl Nat.gcd ilk ∣ eleman by
    exact genel 0 liste uye
  intro ilk kalan
  induction kalan generalizing ilk with
  | nil => intro bos; cases bos
  | cons bas son ilerle =>
      intro var
      simp only [List.foldl_cons]
      rcases List.mem_cons.mp var with ayni | geride
      · subst ayni
        have kucuk : Nat.gcd ilk eleman ∣ eleman := Nat.gcd_dvd_right ilk eleman
        have devam : ∀ (kalanListe : List Nat) (baslangic : Nat),
            kalanListe.foldl Nat.gcd baslangic ∣ baslangic := by
          intro kalanListe
          induction kalanListe with
          | nil => intro baslangic; exact Nat.dvd_refl _
          | cons ilkEleman kalanEleman ilerleDevam =>
              intro baslangic
              simp only [List.foldl_cons]
              exact Nat.dvd_trans (ilerleDevam _) (Nat.gcd_dvd_left _ _)
        exact Nat.dvd_trans (devam son _) kucuk
      · exact ilerle _ geride

def BolmesizProgram (komutlar : List Komut) : Prop :=
  ∀ komut, komut ∈ komutlar → komut.islem ≠ Islem.bol

theorem bolmesiz_kosuda_bolen_korunur (sinir : Nat) (bolen : Nat) :
    ∀ (komutlar : List Komut) (durum sonDurum : Durum) (ek : List Nat),
      (∀ oda sayi, durum oda = some sayi → bolen ∣ sayi) →
      BolmesizProgram komutlar →
      programCalistir sinir komutlar durum [] = some (sonDurum, ek) →
      ∀ sayi, sayi ∈ ek → bolen ∣ sayi := by
  intro komutlar
  induction komutlar with
  | nil =>
      intro durum sonDurum ek _ _ kosu sayi uye
      simp [programCalistir] at kosu
      obtain ⟨_, ekBos⟩ := kosu
      subst ekBos
      cases uye
  | cons komut kalan ilerle =>
      intro durum sonDurum ek bolunur bolmesiz kosu sayi uye
      unfold programCalistir at kosu
      cases adim : komutUygula sinir durum komut with
      | none => simp [adim] at kosu
      | some cift =>
          obtain ⟨yeni, sonuc⟩ := cift
          simp only [adim] at kosu
          rw [kosu_oteleme] at kosu
          cases altKosu : programCalistir sinir kalan yeni [] with
          | none => simp [altKosu] at kosu
          | some altCift =>
              obtain ⟨altDurum, altEk⟩ := altCift
              simp only [altKosu, Option.map_some, Option.some.injEq, Prod.mk.injEq] at kosu
              obtain ⟨_, ekEsit⟩ := kosu
              have kaide := komutUygula_kaideleri_saglar _ _ _ _ _ adim
              obtain ⟨birinci, ikinci, hesap, bir, iki, kaideUc, yaz1, degismedi⟩ := kaide.1
              have sonucEsit : hesap = sonuc := by
                have yaz2 := kaide.2
                rw [yaz1] at yaz2
                exact Option.some.inj yaz2
              subst sonucEsit
              have birinciBolunur := bolunur _ _ bir
              have ikinciBolunur := bolunur _ _ iki
              have sonucBolunur : bolen ∣ hesap := by
                have yasak := bolmesiz komut (List.mem_cons_self ..)
                unfold KaideUc at kaideUc
                obtain ⟨_, _, ozel⟩ := kaideUc
                cases komutIslem : komut.islem with
                | topla =>
                    rw [komutIslem] at ozel
                    obtain ⟨esit, _⟩ := ozel
                    rw [esit]
                    exact Nat.dvd_add birinciBolunur ikinciBolunur
                | cikar =>
                    rw [komutIslem] at ozel
                    obtain ⟨esit, _⟩ := ozel
                    rw [esit]
                    exact Nat.dvd_sub birinciBolunur ikinciBolunur
                | carp =>
                    rw [komutIslem] at ozel
                    obtain ⟨esit, _⟩ := ozel
                    rw [esit]
                    exact Nat.dvd_trans birinciBolunur (Nat.dvd_mul_right birinci ikinci)
                | bol => exact absurd komutIslem yasak
              have yeniBolunur : ∀ oda sayi, yeni oda = some sayi → bolen ∣ sayi := by
                intro oda deger var
                by_cases ayni : oda = komut.yazilan
                · subst ayni
                  rw [yaz1] at var
                  rw [← Option.some.inj var]
                  exact sonucBolunur
                · rw [degismedi oda ayni] at var
                  exact bolunur _ _ var
              have altBolunur := ilerle yeni altDurum altEk yeniBolunur
                (fun altKomut altUye => bolmesiz altKomut (List.mem_cons_of_mem _ altUye)) altKosu
              rw [← ekEsit] at uye
              rcases List.mem_append.mp uye with ilkKisim | geri
              · have esit : sayi = hesap := by simpa using ilkKisim
                rw [esit]
                exact sonucBolunur
              · exact altBolunur sayi geri


theorem bolme_zorunlulugu (vazife : Vazife) (komutlar : List Komut)
    (gecerli : gecerliCozum vazife komutlar = true)
    (kilit : ∃ istenen, istenen ∈ vazife.hedef ∧ ¬ ortakBolenListesi vazife.baslangic ∣ istenen) :
    ∃ komut, komut ∈ komutlar ∧ komut.islem = Islem.bol := by
  obtain ⟨sonDurum, ek, _, _, kosu, kapsama⟩ := gecerli_kosusu vazife komutlar gecerli
  obtain ⟨istenen, hedefte, bolunmez⟩ := kilit
  by_cases varMi : ∃ komut, komut ∈ komutlar ∧ komut.islem = Islem.bol
  · exact varMi
  · exfalso
    have bolmesiz : BolmesizProgram komutlar := by
      intro komut uye esit
      exact varMi ⟨komut, uye, esit⟩
    have baslangicBolunur : ∀ oda sayi, durumBaslangic vazife oda = some sayi →
        ortakBolenListesi vazife.baslangic ∣ sayi := by
      intro oda sayi var
      exact ortak_bolen_her_elemani_boler _ _ (baslangic_degismezi vazife oda sayi var)
    have ekBolunur := bolmesiz_kosuda_bolen_korunur vazife.sinir (ortakBolenListesi vazife.baslangic)
      komutlar (durumBaslangic vazife) sonDurum ek baslangicBolunur bolmesiz kosu
    rcases kapsama istenen hedefte with baslangicta | ekte
    · exact bolunmez (ortak_bolen_her_elemani_boler _ _ baslangicta)
    · exact bolunmez (ekBolunur istenen ekte)

abbrev Terim := Nat × Int

def satirDegeri (deger : Nat → Int) (satir : List Terim) : Int :=
  (satir.map (fun terim => terim.2 * deger terim.1)).sum

def temelMatrisSoy (satir : List Terim) (kucukSutun buyukSutun yeniSutun : Nat) (isaret : Int) : List Terim :=
  match satir.find? (fun terim => terim.1 == buyukSutun) with
  | some (_, satirIsareti) =>
      if (kucukSutun, isaret * satirIsareti) ∈ satir then
        (yeniSutun, satirIsareti) :: ((satir.erase (buyukSutun, satirIsareti)).erase (kucukSutun, isaret * satirIsareti))
      else satir
  | none => satir

theorem toplam_permutasyon (birinci ikinci : List Int) (permutasyon : birinci.Perm ikinci) :
    birinci.sum = ikinci.sum := by
  induction permutasyon with
  | nil => rfl
  | cons eleman _ ilerle => simp [ilerle]
  | swap ilk son liste => simp only [List.sum_cons]; omega
  | trans _ _ ilkIlerle ikinciIlerle => rw [ilkIlerle, ikinciIlerle]

theorem temel_matris_ayirma_degismezi (satir : List Terim) (kucukSutun buyukSutun yeniSutun : Nat)
    (isaret : Int) (deger : Nat → Int) (farkli : kucukSutun ≠ buyukSutun)
    (yeniDeger : deger yeniSutun = deger buyukSutun + isaret * deger kucukSutun) :
    satirDegeri deger (temelMatrisSoy satir kucukSutun buyukSutun yeniSutun isaret) = satirDegeri deger satir := by
  unfold temelMatrisSoy
  cases bulunan : satir.find? (fun terim => terim.1 == buyukSutun) with
  | none => rfl
  | some terim =>
      obtain ⟨sutun, satirIsareti⟩ := terim
      simp only
      by_cases ikinciVar : (kucukSutun, isaret * satirIsareti) ∈ satir
      · rw [if_pos ikinciVar]
        have birinciUye : (sutun, satirIsareti) ∈ satir := List.mem_of_find?_eq_some bulunan
        have sutunEsit : sutun = buyukSutun := by
          have kosul := List.find?_some bulunan
          simpa using kosul
        subst sutunEsit
        have ikinciKalan : (kucukSutun, isaret * satirIsareti) ∈ satir.erase (sutun, satirIsareti) := by
          have ayriKitap : (kucukSutun, isaret * satirIsareti) ≠ (sutun, satirIsareti) := by
            intro esit
            exact farkli (congrArg Prod.fst esit)
          exact (List.mem_erase_of_ne ayriKitap).mpr ikinciVar
        have birinciPerm := List.perm_cons_erase birinciUye
        have ikinciPerm := List.perm_cons_erase ikinciKalan
        unfold satirDegeri
        rw [toplam_permutasyon _ _ (birinciPerm.map (fun terim => terim.2 * deger terim.1))]
        simp only [List.map_cons, List.sum_cons]
        rw [toplam_permutasyon _ _ (ikinciPerm.map (fun terim => terim.2 * deger terim.1))]
        simp only [List.map_cons, List.sum_cons]
        rw [yeniDeger, Int.mul_add, ← Int.mul_assoc, Int.mul_comm satirIsareti isaret, Int.add_assoc]
      · rw [if_neg ikinciVar]


def uygulanir (satir : List Terim) (kucukSutun buyukSutun : Nat) (isaret : Int) : Bool :=
  match satir.find? (fun terim => terim.1 == buyukSutun) with
  | some (_, satirIsareti) => decide ((kucukSutun, isaret * satirIsareti) ∈ satir)
  | none => false

def satirMaliyeti (satir : List Terim) : Nat := satir.length - 1

theorem soyma_satir_maliyeti (satir : List Terim) (kucukSutun buyukSutun yeniSutun : Nat) (isaret : Int)
    (farkli : kucukSutun ≠ buyukSutun) :
    (uygulanir satir kucukSutun buyukSutun isaret = true →
      satirMaliyeti (temelMatrisSoy satir kucukSutun buyukSutun yeniSutun isaret) + 1 = satirMaliyeti satir) ∧
    (uygulanir satir kucukSutun buyukSutun isaret = false →
      temelMatrisSoy satir kucukSutun buyukSutun yeniSutun isaret = satir) := by
  unfold uygulanir temelMatrisSoy
  cases bulunan : satir.find? (fun terim => terim.1 == buyukSutun) with
  | none => simp
  | some terim =>
      obtain ⟨sutun, satirIsareti⟩ := terim
      simp only
      by_cases ikinciVar : (kucukSutun, isaret * satirIsareti) ∈ satir
      · rw [if_pos ikinciVar]
        refine ⟨?_, ?_⟩
        · intro _
          have birinciUye : (sutun, satirIsareti) ∈ satir := List.mem_of_find?_eq_some bulunan
          have sutunEsit : sutun = buyukSutun := by
            have kosul := List.find?_some bulunan
            simpa using kosul
          subst sutunEsit
          have ayriKitap : (kucukSutun, isaret * satirIsareti) ≠ (sutun, satirIsareti) := by
            intro esit
            exact farkli (congrArg Prod.fst esit)
          have ikinciKalan : (kucukSutun, isaret * satirIsareti) ∈ satir.erase (sutun, satirIsareti) :=
            (List.mem_erase_of_ne ayriKitap).mpr ikinciVar
          have uzunBir := List.length_erase_of_mem birinciUye
          have uzunIki := List.length_erase_of_mem ikinciKalan
          have uzunlukEn : 2 ≤ satir.length := by
            have pozitif : 0 < (satir.erase (sutun, satirIsareti)).length :=
              List.length_pos_of_mem ikinciKalan
            omega
          unfold satirMaliyeti
          simp only [List.length_cons]
          omega
        · intro yanlis
          simp [ikinciVar] at yanlis
      · rw [if_neg ikinciVar]
        refine ⟨?_, fun _ => rfl⟩
        intro dogru
        simp [ikinciVar] at dogru

theorem komut_sayisinin_kesin_azalmasi (satirlar : List (List Terim)) (kucukSutun buyukSutun yeniSutun : Nat)
    (isaret : Int) (farkli : kucukSutun ≠ buyukSutun) :
    (satirlar.map (fun satir => satirMaliyeti
        (temelMatrisSoy satir kucukSutun buyukSutun yeniSutun isaret))).sum
      + (satirlar.filter (fun satir => uygulanir satir kucukSutun buyukSutun isaret)).length
      = (satirlar.map satirMaliyeti).sum := by
  induction satirlar with
  | nil => simp
  | cons satir kalan ilerle =>
      have ayrim := soyma_satir_maliyeti satir kucukSutun buyukSutun yeniSutun isaret farkli
      cases durum : uygulanir satir kucukSutun buyukSutun isaret with
      | true =>
          have esit := ayrim.1 durum
          simp only [List.map_cons, List.sum_cons, List.filter_cons, durum, if_true, List.length_cons]
          omega
      | false =>
          have esit := ayrim.2 durum
          simp only [List.map_cons, List.sum_cons, List.filter_cons, durum]
          simp only [Bool.false_eq_true, if_false]
          rw [esit]
          omega

theorem pozitiflerin_toplami_negatif_degil (liste : List Int) (hepsi : ∀ eleman, eleman ∈ liste → 0 < eleman) :
    0 ≤ liste.sum := by
  induction liste with
  | nil => simp
  | cons bas kalan ilerle =>
      have basPozitif := hepsi bas (List.mem_cons_self ..)
      have kalanToplam := ilerle (fun eleman uye => hepsi eleman (List.mem_cons_of_mem _ uye))
      simp only [List.sum_cons]
      omega

def birlestir : Nat → Int → List Int → List Int → Option Int
  | 0, ara, pozitifler, eksiler =>
      if pozitifler = [] ∧ eksiler = [] then some ara else none
  | yakit + 1, ara, pozitifler, [] =>
      match pozitifler with
      | [] => some ara
      | artı :: pozitifKalan => birlestir yakit (ara + artı) pozitifKalan []
  | yakit + 1, ara, pozitifler, eksi :: eksiKalan =>
      if eksi < ara then birlestir yakit (ara - eksi) pozitifler eksiKalan
      else
        match pozitifler with
        | [] => none
        | artı :: pozitifKalan => birlestir yakit (ara + artı) pozitifKalan (eksi :: eksiKalan)

theorem pozitif_ara_deger_guvencesi (yakit : Nat) :
    ∀ (ara : Int) (pozitifler eksiler : List Int),
      0 < ara → (∀ eleman, eleman ∈ pozitifler → 0 < eleman) → (∀ eleman, eleman ∈ eksiler → 0 < eleman) →
      0 < ara + pozitifler.sum - eksiler.sum →
      pozitifler.length + eksiler.length ≤ yakit →
      birlestir yakit ara pozitifler eksiler = some (ara + pozitifler.sum - eksiler.sum) := by
  induction yakit with
  | zero =>
      intro ara pozitifler eksiler _ _ _ _ uzunluk
      cases pozitifler with
      | cons _ _ => simp at uzunluk
      | nil =>
          cases eksiler with
          | cons _ _ => simp at uzunluk
          | nil => simp [birlestir]
  | succ onceki ilerle =>
      intro ara pozitifler eksiler aranPozitif pozitifTum eksiTum toplamPozitif uzunluk
      cases eksiler with
      | nil =>
          cases pozitifler with
          | nil => simp [birlestir]
          | cons artı pozitifKalan =>
              simp only [birlestir]
              have artıPozitif := pozitifTum artı (List.mem_cons_self ..)
              have sonuc := ilerle (ara + artı) pozitifKalan [] (by omega)
                (fun eleman uye => pozitifTum eleman (List.mem_cons_of_mem _ uye)) eksiTum
                (by simp at toplamPozitif ⊢; omega) (by simp at uzunluk ⊢; omega)
              rw [sonuc]
              simp only [List.sum_cons, List.sum_nil]
              congr 1
              omega
      | cons eksi eksiKalan =>
          simp only [birlestir]
          by_cases kucuk : eksi < ara
          · rw [if_pos kucuk]
            have sonuc := ilerle (ara - eksi) pozitifler eksiKalan (by omega) pozitifTum
              (fun eleman uye => eksiTum eleman (List.mem_cons_of_mem _ uye))
              (by simp at toplamPozitif ⊢; omega) (by simp at uzunluk ⊢; omega)
            rw [sonuc]
            simp only [List.sum_cons]
            congr 1
            omega
          · rw [if_neg kucuk]
            cases pozitifler with
            | nil =>
                exfalso
                have kalanToplam := pozitiflerin_toplami_negatif_degil eksiKalan
                  (fun eleman uye => eksiTum eleman (List.mem_cons_of_mem _ uye))
                simp only [List.sum_nil, List.sum_cons] at toplamPozitif
                omega
            | cons artı pozitifKalan =>
                have artıPozitif := pozitifTum artı (List.mem_cons_self ..)
                have sonuc := ilerle (ara + artı) pozitifKalan (eksi :: eksiKalan) (by omega)
                  (fun eleman uye => pozitifTum eleman (List.mem_cons_of_mem _ uye)) eksiTum
                  (by simp at toplamPozitif ⊢; omega) (by simp at uzunluk ⊢; omega)
                show birlestir onceki (ara + artı) pozitifKalan (eksi :: eksiKalan) = _
                rw [sonuc]
                simp only [List.sum_cons]
                congr 1
                omega


def degerProgramiKos (sinir : Nat) : List (Islem × Nat × Nat) → List Nat → Option (List Nat)
  | [], liste => some liste
  | (islem, birinci, ikinci) :: kalan, liste =>
      if birinci ∈ liste ∧ ikinci ∈ liste then
        match islemSonucu sinir islem birinci ikinci with
        | some sonuc => degerProgramiKos sinir kalan (liste ++ [sonuc])
        | none => none
      else none

theorem deger_programi_ulasilir (sinir : Nat) (hedef : List Nat) :
    ∀ (adimlar : List (Islem × Nat × Nat)) (liste son : List Nat),
      degerProgramiKos sinir adimlar liste = some son →
      hedefTamam hedef son = true →
      Ulasilir sinir hedef adimlar.length liste := by
  intro adimlar
  induction adimlar with
  | nil =>
      intro liste son kosu tamam
      simp [degerProgramiKos] at kosu
      subst kosu
      exact Ulasilir.tamam _ _ ((hedefTamam_iff _ _).mp tamam)
  | cons adim kalan ilerle =>
      intro liste son kosu tamam
      obtain ⟨islem, birinci, ikinci⟩ := adim
      unfold degerProgramiKos at kosu
      by_cases uyeler : birinci ∈ liste ∧ ikinci ∈ liste
      · rw [if_pos uyeler] at kosu
        cases hesap : islemSonucu sinir islem birinci ikinci with
        | none => simp [hesap] at kosu
        | some sonuc =>
            simp only [hesap] at kosu
            exact Ulasilir.adim _ _ islem birinci ikinci sonuc uyeler.1 uyeler.2 hesap
              (ilerle _ _ kosu tamam)
      · rw [if_neg uyeler] at kosu
        cases kosu

def rbodMisaliProgrami : List (Islem × Nat × Nat) :=
  [(.topla, 1, 1), (.topla, 2, 1), (.carp, 3, 3), (.carp, 9, 3), (.topla, 27, 3), (.cikar, 30, 1), (.bol, 30, 2)]

theorem rbod_misali_gecerli :
    degerProgramiKos 100000 rbodMisaliProgrami [1] = some [1, 2, 3, 9, 27, 30, 29, 15] := by
  decide

theorem rbod_misali_yedi_adimda_ulasir :
    Ulasilir 100000 [29, 15] 7 [1] :=
  deger_programi_ulasilir 100000 [29, 15] rbodMisaliProgrami [1] _ rbod_misali_gecerli (by decide)

def rbodMisaliVazifesi : Vazife :=
  { baslangic := [1], hedef := [29, 15], sinir := 100000 }

theorem rbod_misali_vazifesi_gecerli : vazifeGecerli rbodMisaliVazifesi = true := by
  decide

theorem rbod_misalinde_sigar : rbodMisaliVazifesi.baslangic.length + 6 ≤ 48 := by
  show 1 + 6 ≤ 48
  omega

theorem rbod_misalinde_alti_adimda_ulasir :
    ara rbodMisaliVazifesi.sinir rbodMisaliVazifesi.hedef 6 rbodMisaliVazifesi.baslangic = true := by
  native_decide

theorem rbod_misalinde_bes_adimda_ulasilamaz :
    ∀ kisa, kisa < 6 →
      ara rbodMisaliVazifesi.sinir rbodMisaliVazifesi.hedef kisa rbodMisaliVazifesi.baslangic = false := by
  intro kisa kisaMi
  have secenekler : kisa = 0 ∨ kisa = 1 ∨ kisa = 2 ∨ kisa = 3 ∨ kisa = 4 ∨ kisa = 5 := by omega
  rcases secenekler with esit | esit | esit | esit | esit | esit <;> subst esit <;> native_decide

theorem rbod_misalinde_en_az_alti_adim : EnAzSure rbodMisaliVazifesi 6 :=
  en_az_sure_denetimi rbodMisaliVazifesi 6 rbod_misali_vazifesi_gecerli rbod_misalinde_sigar
    (by omega) rbod_misalinde_alti_adimda_ulasir rbod_misalinde_bes_adimda_ulasilamaz

end HesapUzayi
