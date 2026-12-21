# Açgözlü seçimin en iyi çözümü bulamadığı küçük karşı örnek
from sirt_cantasi import acgozlu, kaba_kuvvet

agirlik = [10, 20, 30]
deger = [60, 100, 120]
kapasite = 50

print("Oranlar: ", [d / a for a, d in zip(agirlik, deger)])
toplam_ag_deger, ag_secilen = acgozlu(agirlik, deger, kapasite)
print("Açgözlü deger:", toplam_ag_deger, "seçilen nesneler (0'dan başlayarak): ", ag_secilen)
print("En iyi değer (kaba kuvvet): ", kaba_kuvvet(agirlik, deger, kapasite))