# -*- coding: utf-8 -*-
"""Kur'ân Hikmetleri klasörünün yol defteri.

Klasördeki her bölümün adresi burada bir kere yazılır; betikler adresi buradan alır.
Bir klasör yer değiştirirse yalnız bu dosya düzeltilir (Tek Menba Kaidesi, 431).
Mertebelerin tarifi HARITA.md dosyasındadır.

Betiklerde kullanılış:
    import sys, pathlib
    sys.path.insert(0, str(next(p / 'alet' for p in pathlib.Path(__file__).resolve().parents if (p / 'alet' / 'yollar.py').exists())))
    import yollar as Y
"""
from pathlib import Path

KH = Path(__file__).resolve().parents[1]      # kuran_hikmetleri/ (sitenin vitrini)
FIHRIST = KH / '00_FIHRIST.md'                # sûre cetveli ve kimlik düzeni
DEPO = KH.parent                              # deponun kökü

# Altı mertebe
KANUN = KH / 'kanun'
MENBA = KH / 'menba'
DEFTER = KH / 'defter'
ESER = KH / 'eser'
NESIR = KH / 'nesir'
ALET = KH / 'alet'

# Kanun
KOK_KAIDELERI = KANUN / 'KOK_KAIDELERI.md'

# Menba
KAYNAK = MENBA / 'kaynak'
KONU_DIZINI = KAYNAK / 'konu_dizini' / 'KONU_DIZINI.md'   # bir meâlin konu fihristi
VERI_HARICI = MENBA / 'veri_harici'
YOL_ISTIKRASI = MENBA / 'yol_istikrasi'
LUGAT_AJAN_CIKTISI = MENBA / 'lugat_ajan_ciktisi'
AJAN_TERCUME = LUGAT_AJAN_CIKTISI / 'tercume'
AJAN_KIRP = LUGAT_AJAN_CIKTISI / 'kirp'

# Defter
KELIME_KAYDI = DEFTER / 'kelime_kaydi'
KOK_ESAS = DEFTER / 'kok_esas'
AGAC = KOK_ESAS / 'agac'
KATEGORI = KOK_ESAS / 'kategori'
TERCUME = KOK_ESAS / 'tercume'
TERCUME_EK = KOK_ESAS / 'tercume_ek'

# Eser
SURELER = ESER / 'sureler'
MUNASEBET_USULU = ESER / 'munasebet_usulu'
ZARURET_ZINCIRI = ESER / 'zaruret_zinciri'
SORULAR = ESER / 'sorular'
LUGAT_VERISI = ESER / 'lugat_verisi'
NAZM_ELLE = ESER / 'nazm_elle'
RENK_ELLE = ESER / 'renk_elle'
KOK_MADDELERI = ESER / 'kok_maddeleri'
ETIMOLOJI_MADDELERI = ESER / 'etimoloji_maddeleri'
USUL_DENEMELERI = ESER / 'usul_denemeleri'

# Neşir (vitrindeki sayfalar KH altında durur)
ETIMOLOJI_SAYFALARI = KH / 'etimoloji'
GRAFIKLER = KH / 'grafikler'
HTML_GRAFIKLER = KH / 'html_grafikler'
LUGAT_SAYFALARI = NESIR / 'lugat_sayfalari'
LUGAT_KAPAK = NESIR / 'lugat_kapak'
LUGAT_ATLAS = NESIR / 'lugat_atlas'
MUSTAK_LISTESI = NESIR / 'mustak_listesi'
APACIK_KITAP = NESIR / 'apacik_kitap'
KOK_KITABI = NESIR / 'kok_kitabi'
ZIHIN_HARITASI_PNG = NESIR / 'zihin_haritasi_png'
ORNEK = NESIR / 'ornek'

# Âlet
TURETME_MOTORU = ALET / 'turetme_motoru'
KOK_MANALARI = ALET / 'kok_manalari'
LUGAT_AJAN = ALET / 'lugat_ajan'
TALEBE_SUALLERI = ALET / 'talebe_sualleri'
ILLIYET = ALET / 'illiyet'
YAZI = KOK_MANALARI / 'yazi'                   # Amiri yazı tipleri
MUSHAF = KOK_MANALARI / 'mushaf'
