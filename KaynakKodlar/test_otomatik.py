import random
from sirt_cantasi import (girdi_uret, kaba_kuvvet, acgozlu, geri_izleme, dinamik_programlama_bellekli, dinamik_programlama_tablolu)

TEST_SAYISI = 150
rand = random.Random(42) 

basarisiz_test = 0
acgozlu_dusuk_deger = 0

for t in range(TEST_SAYISI):
    n = rand.randint(1, 18)
    tur = "iliskisiz" if t % 2 == 0 else "iliskili"
    agirlik, deger = girdi_uret(n, tur, seed=t)
    kapasite = rand.randint(1, sum(agirlik))
    
    referans = kaba_kuvvet(agirlik, deger, kapasite)
    gi = geri_izleme(agirlik, deger, kapasite)
    dpb = dinamik_programlama_bellekli(agirlik, deger, kapasite)
    dpt, secilen = dinamik_programlama_tablolu(agirlik, deger, kapasite)
    ag, _ = acgozlu(agirlik, deger, kapasite)
    
    toplam_secilen_agirlik = sum(agirlik[i] for i in secilen)
    toplam_secilen_deger = sum(deger[i] for i in secilen)
    
    if not (gi == referans and dpb == referans and dpt == referans and toplam_secilen_agirlik <= kapasite and toplam_secilen_deger == referans and ag <= referans):
        basarisiz_test += 1
        print("HATA: test", t, "n =", n, "W =", kapasite, "tur =", tur)
        print("  kaba kuvvet:", referans, "geri izleme:", gi, "dp bellekli:", dpb, "dp tablolu:", dpt, "acgozlu:", ag)
        
    if ag < referans:
        acgozlu_dusuk_deger += 1
print("Toplam test sayısı:", TEST_SAYISI)
print("Başarısız test sayısı:", basarisiz_test)
print("Açgözlü algoritma daha düşük değer veren test sayısı:", acgozlu_dusuk_deger)
if basarisiz_test == 0:
    print("Geri izleme ve iki DP sürümü her testte kaba kuvvet ile aynı sonucu verdi.")