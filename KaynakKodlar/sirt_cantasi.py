import random
import sys

sys.setrecursionlimit(10000) # Dynamic Programming özyinelemeli olduğu için sınırını yükseltiyoruz.

def girdi_uret(n, tur, seed): # n nesnelik ranstgele girdi üretme
    rand = random.Random(seed)
    agirlik = [rand.randint(1, 100) for _ in range(n)] # nesne ağırlıkları
    if tur == "iliskisiz": # agirlik ile deger birbirinden bağımsız
        deger = [rand.randint(1, 1000) for _ in range(n)] # nesne değerleri
    else: # agirlik ile deger birbirine bağlı
        deger = [a + 10 for a in agirlik]
    return agirlik, deger

def kaba_kuvvet(agirlik, deger, kapasite): # kapasite çantanın maks kapsitesi
    n = len(agirlik)
    en_iyi_deger = [0] # en iyi değer başlangıçta 0 liste yapısı ile iç fonksiyon değiştirilebilir
    
    def dene(i, toplam_agirlik, toplam_deger):
        if i == n: # tüm nesnelere bakıldıysa
            if toplam_agirlik <= kapasite and toplam_deger > en_iyi_deger[0]:
                en_iyi_deger[0] = toplam_deger
            return
        dene (i + 1, toplam_agirlik, toplam_deger) # i. nesneyi çantaya eklemeden diğer nesneye geç
        dene (i + 1, toplam_agirlik + agirlik[i], toplam_deger + deger[i]) # i. nesneyi çantaya ekle ve diğer nesneye geç
    dene(0, 0, 0) # başlangıçta 0. nesneden başla, toplam ağırlık ve değer 0
    return en_iyi_deger[0]

def acgozlu(agirlik, deger, kapasite):
    n = len(agirlik)
    siralanmis_nesneler = sorted(range(n), key=lambda i: deger[i] / agirlik[i], reverse=True) # değer/ağırlık oranına göre nesneleri sırala
    toplam_agirlik = 0
    toplam_deger = 0
    secilen = []
    for i in siralanmis_nesneler:
        if toplam_agirlik + agirlik[i] <= kapasite: # çantaya sığarsa
            secilen.append(i)
            toplam_agirlik += agirlik[i]
            toplam_deger += deger[i]
    return toplam_deger, secilen

def geri_izleme(agirlik, deger, kapasite):
    n = len(agirlik)
    sira = sorted(range(n), key=lambda i: deger[i] / agirlik[i], reverse=True) # değer/ağırlık oranına göre nesneleri sırala
    siralanmis_agirlik = [agirlik[i] for i in sira]
    siralanmis_deger = [deger[i] for i in sira]
    en_iyi_deger = [0]
    
    def ust_sinir(i, kalan_kapasite, simdiki_deger):
        sinir = simdiki_deger
        while i < n and siralanmis_agirlik[i] <= kalan_kapasite: # sığan nesneleri ekle
            kalan_kapasite -= siralanmis_agirlik[i]
            sinir += siralanmis_deger[i]
            i += 1
        if i < n: # sığmayan nesneler için sığma oranını ekle
            sinir += siralanmis_deger[i] * (kalan_kapasite / siralanmis_agirlik[i])
        return sinir
    
    def ara(i, kalan, simdiki_deger):
        if simdiki_deger > en_iyi_deger[0]:
            en_iyi_deger[0] = simdiki_deger
        if i == n: # tüm nesnelere bakıldıysa
            return
        if ust_sinir(i, kalan, simdiki_deger) <= en_iyi_deger[0]: # üst sınır en iyi değerden küçükse dallanmayı durdur
            return
        if siralanmis_agirlik[i] <= kalan: # i. nesneyi çantaya ekleme
            ara(i + 1, kalan - siralanmis_agirlik[i], simdiki_deger + siralanmis_deger[i])
        ara(i + 1, kalan, simdiki_deger) # i. nesneyi çantaya eklemeden diğer nesneye geç
    ara(0, kapasite, 0) # başlangıçta 0. nesneden başla, kalan kapasite çantanın kapasitesi, simdiki değer 0
    return en_iyi_deger[0]

def dinamik_programlama_bellekli(agirlik, deger, kapasite):
    n = len(agirlik)
    bellek = [[-1] * (kapasite + 1) for _ in range(n + 1)] # bellek tablosu, -1 ile başlatılır
            
    def fonksiyon(i, kalan_kapasite):
        if i == 0: # tüm nesneler incelendiğinde
            return 0
        if bellek[i][kalan_kapasite] != -1: # daha önce hesaplandıysa
            return bellek[i][kalan_kapasite]
        sonuc = fonksiyon(i - 1, kalan_kapasite) # i. nesneyi çantaya eklemeden diğer nesneye geç
        if agirlik[i - 1] <= kalan_kapasite: # i. nesneyi çantaya ekleyebiliyorsak
            alirsam = deger[i - 1] + fonksiyon(i - 1, kalan_kapasite - agirlik[i - 1]) # i. nesneyi çantaya ekle ve diğer nesneye geç
            if alirsam > sonuc:
                sonuc = alirsam
        bellek[i][kalan_kapasite] = sonuc # sonucu belleğe kaydet
        return sonuc
    return fonksiyon(n, kapasite) # başlangıçta tüm nesneler ve çanta kapasitesi ile başla    


    
def dinamik_programlama_tablolu(agirlik, deger, kapasite):
    n = len(agirlik)
    tablo = [[0] * (kapasite + 1) for _ in range(n + 1)] # tablo[i][kalan_kapasite], ilk satır/sütun 0
    for i in range(1, n + 1):
        siralanmis_agirlik = agirlik[i - 1]
        siralanmis_deger = deger[i - 1]
        for kalan_kapasite in range(kapasite + 1):
            tablo[i][kalan_kapasite] = tablo[i - 1][kalan_kapasite] # i. nesneyi almadan önceki en iyi değeri koru
            if siralanmis_agirlik <= kalan_kapasite and tablo[i - 1][kalan_kapasite - siralanmis_agirlik] + siralanmis_deger > tablo[i][kalan_kapasite]:
                tablo[i][kalan_kapasite] = tablo[i - 1][kalan_kapasite - siralanmis_agirlik] + siralanmis_deger # nesneyi almayı tercih et
    secilen_nesneler = []
    kalan_kapasite = kapasite
    for i in range(n, 0, -1):
        if tablo[i][kalan_kapasite] != tablo[i - 1][kalan_kapasite]: # i. nesne çantaya eklenmişse
            secilen_nesneler.append(i - 1)
            kalan_kapasite -= agirlik[i - 1]
    return tablo[n][kapasite], secilen_nesneler # en iyi değer ve seçilen nesneler