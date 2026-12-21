import csv
import time
import os
from sirt_cantasi import (girdi_uret, kaba_kuvvet, acgozlu, geri_izleme, dinamik_programlama_bellekli, dinamik_programlama_tablolu)

PROJE_KLASORU = os.path.dirname(os.path.abspath(__file__))

DENEY_SAYISI = 5
TURLER = ["iliskisiz", "iliskili"]

N_DEGERLERI = {
    "kaba_kuvvet": [10, 15, 20, 25],
    "geri_izleme": [10, 20, 30, 40, 50],
    "acgozlu": [10, 25, 50, 100, 250, 500, 1000],
    "dinamik_programlama_bellekli": [10, 25, 50, 100, 250, 500, 1000],
    "dinamik_programlama_tablolu": [10, 25, 50, 100, 250, 500, 1000],
}

FONKSIYON = {
    "kaba_kuvvet": kaba_kuvvet,
    "geri_izleme": geri_izleme,
    "acgozlu": lambda nesne_agirlik, nesne_deger, kapasite: acgozlu(nesne_agirlik, nesne_deger, kapasite)[0],
    "dinamik_programlama_bellekli": dinamik_programlama_bellekli,
    "dinamik_programlama_tablolu": lambda nesne_agirlik, nesne_deger, kapasite: dinamik_programlama_tablolu(nesne_agirlik, nesne_deger, kapasite)[0],
}

def sure_olc(fonksiyon, agirlik, deger, kapasite):
    baslangic = time.perf_counter()
    sonuc = fonksiyon(agirlik, deger, kapasite)
    return time.perf_counter() - baslangic, sonuc

satirlar = []
for tur in TURLER:
    for fonksiyon_adi, n_degerleri in N_DEGERLERI.items():
        for n in n_degerleri:
            kapasite = 10 * n
            for tekrar in range(DENEY_SAYISI):
                seed = 1000 * n + tekrar # her tekrar için farklı rastgele girdi üretmek için seed
                agirlik, deger = girdi_uret(n, tur, seed)
                sure, sonuc = sure_olc(FONKSIYON[fonksiyon_adi], agirlik, deger, kapasite)
                
                sapma = ""
                if fonksiyon_adi == "acgozlu":
                    en_iyi_deger = dinamik_programlama_tablolu(agirlik, deger, kapasite)[0]
                    sapma = 100 * (en_iyi_deger - sonuc) / en_iyi_deger
                    
                satirlar.append([fonksiyon_adi, tur, n ,kapasite , tekrar+1, sure, sonuc, sapma])
            print(fonksiyon_adi, tur, "n =", n, "tamam", flush=True)
dosya_yolu = os.path.join(PROJE_KLASORU, "deney_sonuclari.csv")
with open(dosya_yolu, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow([
        "Fonksiyon", "Tur", "N", "Kapasite", "Tekrar",
        "Sure (saniye)", "Sonuc", "Sapma (%)"
    ])
    writer.writerows(satirlar)
print("Deneyler tamamlandı. Sonuçlar 'deney_sonuclari.csv' dosyasına kaydedildi.")