# 0/1 Sırt Çantası Problemi — Algoritma Analizi Projesi

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Algoritma Analizi](https://img.shields.io/badge/Ders-Algoritma%20Analizi-green)
![Problem](https://img.shields.io/badge/Problem-0%2F1%20Knapsack-orange)

Bu proje, **0/1 Sırt Çantası (0/1 Knapsack) Problemi** için geliştirilen beş farklı algoritmik yaklaşımın teorik ve deneysel olarak karşılaştırılmasını, doğruluk testlerini, karşı örnek analizini ve gerçek hayat bir bütçe optimizasyonu uygulamasını içerir.

Detaylı proje raporuna buradan ulaşabilirsiniz: [24360859015_Sirt_Cantasi_Raporu.pdf](24360859015_Sirt_Cantasi_Raporu.pdf)

---

## İncelenen Algoritmalar

| Algoritma | Fonksiyon Adı | Yaklaşım | Zaman Karmaşıklığı | Alan Karmaşıklığı | Kesin Çözüm |
|---|---|---|---|---|---|
| **Kaba Kuvvet** | `kaba_kuvvet` | Tüm alt kümeleri özyinelemeli arama | $O(2^n)$ | $O(n)$ | Evet |
| **Geri İzleme (Dal ve Sınır)** | `geri_izleme` | Kesirli üst sınır ile budamalı arama | En kötü $O(2^n)$ | $O(n)$ | Evet |
| **Açgözlü** | `acgozlu` | Değer/ağırlık oranına göre sıralama | $O(n \log n)$ | $O(n)$ | Hayır |
| **Dinamik Programlama (Bellekli)** | `dinamik_programlama_bellekli` | Yukarıdan aşağıya (Top-Down / Memoization) | $O(n \cdot W)$ | $O(n \cdot W)$ | Evet |
| **Dinamik Programlama (Tablolu)** | `dinamik_programlama_tablolu` | Aşağıdan yukarıya (Bottom-Up / Tabulation) | $O(n \cdot W)$ | $O(n \cdot W)$ | Evet |

> Burada $n$ nesne sayısını, $W$ ise sırt çantasının kapasitesini ifade eder.

---

## Proje Yapısı

```text
.
├── 24360859015_Sirt_Cantasi_Raporu.pdf   # Proje raporu
├── README.md
└── KaynakKodlar/
    ├── sirt_cantasi.py                   # 5 algoritmanın ve girdi üretecinin implementasyonu
    ├── test_otomatik.py                  # 150 rastgele test ile otomatik doğrulama
    ├── karsi_ornek.py                    # Açgözlü algoritmanın yanıldığı küçük karşı örnek
    ├── deney.py                          # Performans ve sapma deneyleri (CSV üretir)
    ├── analiz.py                         # Deney verilerinden tablo ve grafik üretimi
    ├── uygulama.py                       # Gerçek hayat senaryosu: Spor salonu ekipman seçimi
    ├── deney_sonuclari.csv               # Ham deney ölçümleri
    ├── deney_analizi.txt                 # Özet karmaşıklık ve sapma tabloları
    ├── grafik_iliskisiz.png              # İlişkisiz girdiler için Süre - N grafiği
    └── grafik_iliskili.png               # Güçlü ilişkili girdiler için Süre - N grafiği
```

---

## Deneysel Sonuçlar

Deneyler, $W = 10n$ kapasite kuralıyla her $n$ değeri için **5 tekrar** üzerinden iki farklı veri dağılımında yürütülmüştür:
- **İlişkisiz (Uncorrelated):** Ağırlık $[1, 100]$ ve değer $[1, 1000]$ birbirinden bağımsız rastgele seçilir.
- **Güçlü İlişkili (Strongly Correlated):** Değer, ağırlığa bağlı olarak $\text{değer} = \text{ağırlık} + 10$ şeklinde üretilir.

### Çalışma Süresi Grafikleri (Log-Log)

| İlişkisiz Girdiler | Güçlü İlişkili Girdiler |
|---|---|
| ![İlişkisiz Girdi Grafiği](KaynakKodlar/grafik_iliskisiz.png) | ![Güçlü İlişkili Girdi Grafiği](KaynakKodlar/grafik_iliskili.png) |

### Öne Çıkan Gözlemler

- **Kaba Kuvvet ($O(2^n)$):** $n = 25$ değerinde dahi ortalama **6.6–7.5 saniyeye** ulaşarak büyük girdilerde kullanılamaz hale gelir.
- **Geri İzleme (Dal ve Sınır):** Kesirli üst sınır budaması sayesinde ilişkisiz girdilerde $n = 50$ için yalnızca **0.000107 sn** sürerken, güçlü ilişkili girdilerde budama zorlaştığı için **0.008612 sn** sürmektedir.
- **Dinamik Programlama:** $n = 1000, W = 10000$ ölçeğinde tablolu sürüm (**~1.62 sn**), özyineleme maliyeti olmayan yapısı sayesinde bellekli sürümden (**~4.76–5.05 sn**) yaklaşık **3 kat daha hızlı** çalışmıştır.
- **Açgözlü Algoritma ($O(n \log n)$):** $n = 1000$ için **< 0.0003 sn** ile açık ara en hızlı yöntemdir, ancak her zaman optimum çözümü garanti etmez.

### Açgözlü Algoritmanın Optimumdan Sapması (%)

| $N$ | İlişkisiz Ort. (%) | İlişkisiz Maks. (%) | Güçlü İlişkili Ort. (%) | Güçlü İlişkili Maks. (%) |
|---:|---:|---:|---:|---:|
| 10 | 1.252 | 6.260 | 13.247 | 25.180 |
| 25 | 1.857 | 7.191 | 5.317 | 9.143 |
| 50 | 0.640 | 2.118 | 3.376 | 6.377 |
| 100 | 0.211 | 0.649 | 1.644 | 2.431 |
| 250 | 0.016 | 0.042 | 0.594 | 0.912 |
| 500 | 0.026 | 0.063 | 0.436 | 0.536 |
| 1000 | 0.013 | 0.024 | 0.223 | 0.275 |

---

## Gerçek Hayat Uygulaması: Spor Salonu Kurma Problemi

`KaynakKodlar/uygulama.py` dosyasında, toplam maliyeti **1.825.000 TL** olan **30 farklı spor ekipmanı** arasından **1.200.000 TL** bütçe ile en yüksek toplam fayda puanını elde etme problemi modellenmiştir:

| Yöntem | Kullanılan Bütçe | Toplam Fayda Puanı | Sapma |
|---|---:|---:|---:|
| **Dinamik Programlama (Tablolu)** | 1.195.000 TL | **1760** | %0.00 (Optimum) |
| **Geri İzleme (Doğrulama)** | 1.195.000 TL | **1760** | %0.00 (Optimum) |
| **Açgözlü Yaklaşım** | 1.130.000 TL | 1707 | **%3.01** (53 puan kayıp) |

Açgözlü algoritma, fayda/maliyet oranına odaklandığı için bütçenin 70.000 TL'sini verimli değerlendirememiş; optimum çözümde yer alan *Koşu bandı* ve *Dambıl seti* yerine *Leg curl* ve *Triceps pushdown istasyonu* seçimini yapmıştır.

---

## Kurulum ve Çalıştırma

Proje temel olarak Python standart kütüphanesini kullanır. Sadece grafik üretimi (`analiz.py`) için `matplotlib` gereklidir.

```bash
# Grafik üretimi için (opsiyonel)
pip install matplotlib
```

`KaynakKodlar` klasörüne geçerek ilgili betikleri çalıştırabilirsiniz:

```bash
cd KaynakKodlar

# 1. Otomatik doğruluk testleri (150 rastgele test)
python test_otomatik.py

# 2. Açgözlü algoritma karşı örneği (Açgözlü: 160, Optimum: 220)
python karsi_ornek.py

# 3. Spor salonu kurma uygulaması
python uygulama.py

# 4. Performans deneylerini yeniden çalıştırma (deney_sonuclari.csv üretir)
python deney.py

# 5. Deney analizi tabloları ve grafiklerini üretme
python analiz.py
```

---

## Geliştirici

**Yunus Emre Aydınlı**
- GitHub: [@yemreaydinli](https://github.com/yemreaydinli)
