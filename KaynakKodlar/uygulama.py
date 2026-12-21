
# Uygulama: Sınırlı bütçeyle spor salonu kurma problemi
# 30 farklı spor ekipmanı seçeneği var.
# Toplam yatırım bütçesi 1.200.000 TL.
# Maliyetler 1.000 TL biriminde (ör. 95 = 95.000 TL),
# faydalar 1-100 arası puanlardır.

from sirt_cantasi import acgozlu, dinamik_programlama_tablolu, geri_izleme

# (ekipman adı, maliyet [x1000 TL], fayda puanı)
nesneler = [
    ("Koşu bandı",                    95, 95),
    ("Eliptik bisiklet",              65, 78),
    ("Dikey kondisyon bisikleti",     45, 65),
    ("Yatay kondisyon bisikleti",     55, 68),
    ("Kürek çekme makinesi",          60, 80),
    ("Smith machine",                110, 94),
    ("Cable crossover",              120, 98),
    ("Leg press",                     85, 88),
    ("Leg extension",                 65, 72),
    ("Leg curl",                      65, 72),
    ("Chest press",                   75, 85),
    ("Shoulder press",                70, 76),
    ("Lat pulldown",                  70, 88),
    ("Seated row",                    65, 82),
    ("Pec deck",                      65, 73),
    ("Hip thrust makinesi",           85, 78),
    ("Squat rack",                    55, 95),
    ("Bench press sehpası",           22, 78),
    ("Ayarlanabilir bench",           18, 72),
    ("Dambıl seti",                  100, 98),
    ("Halter seti",                   45, 90),
    ("Ağırlık plakaları seti",        50, 88),
    ("Kettlebell seti",               28, 65),
    ("Barfiks istasyonu",             25, 72),
    ("Dip istasyonu",                 20, 58),
    ("Triceps pushdown istasyonu",    65, 68),
    ("Abdominal crunch makinesi",     55, 72),
    ("Back extension makinesi",       35, 62),
    ("Fonksiyonel antrenman istasyonu",100, 92),
    ("Step platform seti",            12, 48),
]

kapasite = 1200  # 1.200.000 TL

nesne_agirliklari = [nesne[1] for nesne in nesneler]
nesne_degerleri = [nesne[2] for nesne in nesneler]


def secilen_nesneleri_yazdir(baslik, secilen_nesneler):
    toplam_agirlik = sum(nesne_agirliklari[i] for i in secilen_nesneler)
    toplam_deger = sum(nesne_degerleri[i] for i in secilen_nesneler)

    print(baslik)

    for i in sorted(secilen_nesneler):
        print(
            "  -", nesneler[i][0],
            "(", nesneler[i][1] * 1000, "TL, puan", nesneler[i][2], ")"
        )

    print("  Toplam maliyet:", toplam_agirlik * 1000, "TL, Toplam fayda:", toplam_deger)
    print()

    return toplam_agirlik, toplam_deger


print("Ekipman sayısı:", len(nesneler), " Bütçe:", kapasite * 1000, "TL")
print("Tüm ekipmanların toplam maliyeti:", sum(nesne_agirliklari) * 1000, "TL")
print()

en_iyi_deger, en_iyi_secilen_nesneler = dinamik_programlama_tablolu(
    nesne_agirliklari, nesne_degerleri, kapasite
)

acgozlu_deger, acgozlu_secilen_nesneler = acgozlu(
    nesne_agirliklari, nesne_degerleri, kapasite
)

secilen_nesneleri_yazdir(
    "EN İYİ ÇÖZÜM (dinamik programlama):",
    en_iyi_secilen_nesneler
)

secilen_nesneleri_yazdir(
    "AÇGÖZLÜ ÇÖZÜM (fayda/maliyet oranına göre):",
    acgozlu_secilen_nesneler
)

geri_izleme_degeri = geri_izleme(
    nesne_agirliklari, nesne_degerleri, kapasite
)

print("Geri izleme sonucu (doğrulama):", geri_izleme_degeri)

fark = en_iyi_deger - acgozlu_deger
sapma_yuzdesi = 100 * fark / en_iyi_deger

print("Fark:", fark, "puan  (%.2f %% sapma)" % sapma_yuzdesi)


# Açgözlünün seçmediği ama en iyi çözümde olan / tersi ekipmanlar
sadece_en_iyi_cozumde = (
    set(en_iyi_secilen_nesneler) - set(acgozlu_secilen_nesneler)
)

sadece_acgozlu_cozumde = (
    set(acgozlu_secilen_nesneler) - set(en_iyi_secilen_nesneler)
)

print(
    "Sadece en iyi çözümde olanlar:",
    [nesneler[i][0] for i in sorted(sadece_en_iyi_cozumde)]
)

print(
    "Sadece açgözlü çözümde olanlar:",
    [nesneler[i][0] for i in sorted(sadece_acgozlu_cozumde)]
)


# Ek: Farklı bütçelerde açgözlü her zaman en iyiyi bulamıyor mu?
print()
print("Farklı bütçelerde karşılaştırma:")
print("Bütçe(TL)     En iyi  Açgözlü  Sapma(%)")

for kapasite in range(700, 1501, 100):
    en_iyi_deger, _ = dinamik_programlama_tablolu(
        nesne_agirliklari, nesne_degerleri, kapasite
    )

    acgozlu_deger, _ = acgozlu(
        nesne_agirliklari, nesne_degerleri, kapasite
    )

    sapma_yuzdesi = 100 * (en_iyi_deger - acgozlu_deger) / en_iyi_deger

    print(
        "%10d  %6d  %7d  %7.2f"
        % (kapasite * 1000, en_iyi_deger, acgozlu_deger, sapma_yuzdesi)
    )
