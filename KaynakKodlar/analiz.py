# deney_sonuclari.csv dosyasını okuyup tablo ve grafik üretir.

import csv
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJE_KLASORU = os.path.dirname(os.path.abspath(__file__))

# CSV dosyasını oku
deney_verileri = {}  # (fonksiyon_adi, tur, n) -> süre listesi
sapma_verileri = {}  # (tur, n) -> açgözlü sapma listesi

dosya_yolu = os.path.join(PROJE_KLASORU, "deney_sonuclari.csv")

with open(dosya_yolu, "r", newline="", encoding="utf-8") as dosya:
    for satir in csv.DictReader(dosya):
        anahtar = (satir["Fonksiyon"], satir["Tur"], int(satir["N"]))
        deney_verileri.setdefault(anahtar, []).append(float(satir["Sure (saniye)"]))

        if satir["Fonksiyon"] == "acgozlu":
            sapma_verileri.setdefault((satir["Tur"], int(satir["N"])), []).append(
                float(satir["Sapma (%)"]))


def ortalama_hesapla(liste):
    return sum(liste) / len(liste)


# Teorik zaman karmaşıklığı fonksiyonları
def karmasiklik_tahmini(fonksiyon_adi, n):
    kapasite = 10 * n

    if fonksiyon_adi in ("kaba_kuvvet", "geri_izleme"):
        return 2 ** n
    if fonksiyon_adi == "acgozlu":
        return n * math.log2(n)
    return n * kapasite  # Dinamik programlama yaklaşımları


FONKSIYON_ADLARI = {
    "kaba_kuvvet": "Kaba kuvvet",
    "geri_izleme": "Geri izleme",
    "acgozlu": "Açgözlü",
    "dinamik_programlama_bellekli": "DP (bellekli)",
    "dinamik_programlama_tablolu": "DP (tablolu)"
}

TUR_ADLARI = {
    "iliskisiz": "İlişkisiz",
    "iliskili": "Güçlü ilişkili"
}

FONKSIYONLAR = list(FONKSIYON_ADLARI.keys())

# Analiz sonuçlarını dosyaya yaz
cikti_yolu = os.path.join(PROJE_KLASORU, "deney_analizi.txt")
cikti = open(cikti_yolu, "w", encoding="utf-8")


def yaz(metin=""):
    print(metin)
    cikti.write(metin + "\n")


# 1. Ortalama süre ve karmaşıklık oranı tabloları
for tur in ["iliskisiz", "iliskili"]:
    yaz("### " + TUR_ADLARI[tur])
    yaz("| Fonksiyon | N | Kapasite | Ort. süre (sn) | Öngörülen f(n) | Süre / f(n) |")
    yaz("|---|---|---|---|---|---|")

    for fonksiyon_adi in FONKSIYONLAR:
        for (kayitli_fonksiyon, kayitli_tur, n), sureler in sorted(
            deney_verileri.items(), key=lambda x: x[0][2]
        ):
            if kayitli_fonksiyon == fonksiyon_adi and kayitli_tur == tur:
                ortalama_sure = ortalama_hesapla(sureler)
                karmasiklik = karmasiklik_tahmini(fonksiyon_adi, n)

                yaz("| %s | %d | %d | %.6f | %.3g | %.3g |" %
                    (FONKSIYON_ADLARI[fonksiyon_adi], n, 10 * n,
                     ortalama_sure, karmasiklik, ortalama_sure / karmasiklik))
    yaz()


# 2. Açgözlü algoritmanın optimum çözümden sapma tablosu
yaz("### Açgözlü çözümün en iyiden sapması (%, 5 tekrarın ortalaması / en büyüğü)")
yaz("| N | İlişkisiz ort. | İlişkisiz en büyük | İlişkili ort. | İlişkili en büyük |")
yaz("|---|---|---|---|---|")

for n in [10, 25, 50, 100, 250, 500, 1000]:
    iliskisiz_sapmalar = sapma_verileri[("iliskisiz", n)]
    iliskili_sapmalar = sapma_verileri[("iliskili", n)]

    yaz("| %d | %.3f | %.3f | %.3f | %.3f |" %
        (n, ortalama_hesapla(iliskisiz_sapmalar), max(iliskisiz_sapmalar),
         ortalama_hesapla(iliskili_sapmalar), max(iliskili_sapmalar)))
yaz()


# 3. Çalışma süresi - nesne sayısı grafikleri
for tur in ["iliskisiz", "iliskili"]:
    plt.figure(figsize=(7, 4.5))

    for fonksiyon_adi in FONKSIYONLAR:
        grafik_noktalari = sorted(
            (n, ortalama_hesapla(sureler))
            for (kayitli_fonksiyon, kayitli_tur, n), sureler in deney_verileri.items()
            if kayitli_fonksiyon == fonksiyon_adi and kayitli_tur == tur
        )

        plt.plot(
            [nokta[0] for nokta in grafik_noktalari],
            [nokta[1] for nokta in grafik_noktalari],
            marker="o",
            label=FONKSIYON_ADLARI[fonksiyon_adi]
        )

    plt.yscale("log")
    plt.xscale("log")
    plt.xlabel("N (nesne sayısı)")
    plt.ylabel("Ortalama süre (saniye)")
    plt.title("Süre - N grafiği (" + TUR_ADLARI[tur] + " girdi, kapasite = 10N)")
    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    
    grafik_yolu = os.path.join(PROJE_KLASORU, "grafik_" + tur + ".png")
    plt.savefig(grafik_yolu, dpi=150)
    plt.close()

cikti.close()