"""
Yapılması Gerekenler:
1. Fonksiyon Yazma:
---en_cok_satan(kitaplar) → En çok satan kitabın bilgilerini döndürsün.
---yazar_satislari(kitaplar) → Her yazarın toplam satışını bir sözlük olarak döndürsün.

2. Liste ve Küme İşlemleri:
---Tüm kitap türlerini (tur) küme halinde çıkarın (tekrar eden türler olmadan).
---Satış adedi 1000’den fazla olan kitapların isimlerini bir listede toplayın.

3. Lambda / Filter / Map Kullanımı:
---filter ile 2020’den sonra çıkan kitapları süzün.
---map ile tüm satış adetlerini %10 artırılmış şekilde yeni bir listeye aktarın.
---sorted + lambda ile kitapları satış miktarına göre azalan şekilde sıralayın.

4. İstatistiksel Analiz:
---Ortalama satış adedini bulun.
---En çok satış yapan türü bulun.
---Satışların standart sapmasını hesaplamak için statistics modülünü kullanın.

5. Ekstra (Zorlayıcı): Train/Test Simülasyonu
---Kitap listesini rastgele %70 eğitim (train), %30 test verisine ayırın (random.sample).
---Eğitim verisinden yazarların ortalama satışını hesaplayın.
---Test verisinde, hangi kitapların satışlarının bu ortalamanın üzerinde olduğunu kontrol edin.
"""

#Veri:
kitaplar = [
 {"isim": "Veri Bilimi 101", "yazar": "Ali", "tur": "Bilim", "satis": 1200, "yil": 2021},
 {"isim": "Python ile Yapay Zeka", "yazar": "Ayşe", "tur": "Bilim", "satis": 950, "yil": 2020},
 {"isim": "İstatistik Temelleri", "yazar": "Ali", "tur": "Akademik", "satis": 700, "yil": 2019},
 {"isim": "Makine Öğrenmesi", "yazar": "Can", "tur": "Bilim", "satis": 1800, "yil": 2022},
 {"isim": "Veri Görselleştirme", "yazar": "Deniz", "tur": "Sanat", "satis": 400, "yil": 2018},
 {"isim": "Matematiksel Modelleme", "yazar": "Ali", "tur": "Akademik", "satis": 1500, "yil": 2021},
 {"isim": "Bilgi Toplumu", "yazar": "Ayşe", "tur": "Sosyal", "satis": 600, "yil": 2022}
]

#1. Fonksiyon Yazma:
def en_cok_satan(kitaplar):
    satis_adedi = list()
    sozluk = dict()
    for eleman in kitaplar:
        sozluk[eleman["isim"]] = eleman["satis"]
    satis_adedi = sorted([(b, a) for a,b in sozluk.items()], reverse=True)
    print("En çok satan kitap:", satis_adedi[0][1])

def yazar_satislari(kitaplar):
    sozluk = dict()
    for eleman in kitaplar:
        sozluk[eleman["yazar"]] = sozluk.get(eleman["yazar"], 0) + eleman["satis"]
    print("Yazar satışları:", sozluk)

en_cok_satan(kitaplar)
yazar_satislari(kitaplar)

#2. Liste ve Küme İşlemleri:
tur = []
for eleman in kitaplar:
    tur.append(eleman["tur"])
tur = set(tur)
print("Türler:", tur)

binden_buyuk = []
for eleman in kitaplar:
    if eleman["satis"] > 1000:
        binden_buyuk.append(eleman["isim"])
    else:
        continue
print("1000’den fazla satan kitaplar:", binden_buyuk)

#3. Lambda / Filter / Map Kullanımı:
suzgec = []
for eleman in kitaplar:
    suzgec.append((eleman["yil"], eleman["satis"]))
suzgec = list(filter(lambda x: x[0] > 2020, suzgec))
print(suzgec)
suzgec = list(map(lambda x: (x[0], x[1] * 1.1), suzgec))
print(suzgec)
suzgec = sorted(suzgec, key = lambda x: x[1], reverse = True)
print("2020'den sonra çıkmış ve satış adetleri %10 arttırılmış olan kitapların satış adedi")
print("azalacak biçinde sıralanmış hali:", suzgec)

#4. İstatistiksel Analiz:
from statistics import mean
from statistics import stdev

satislar = []
for eleman in kitaplar:
    satislar.append(eleman["satis"])
ortalama = mean(satislar)
sapma = stdev(satislar)
print("Ortalama satış:", ortalama)
print("Standart sapma:", sapma)

satis_adedi2 = list()
sozluk2 = dict()
for eleman in kitaplar:
    sozluk2[eleman["tur"]] = sozluk2.get(eleman["tur"], 0) + eleman["satis"]
satis_adedi2 = sorted([(b, a) for a,b in sozluk2.items()], reverse=True)
en_cok_satan_tur = satis_adedi2[0][1]
print("En çok satış yapan tür:", en_cok_satan_tur)

#5. Ekstra (Zorlayıcı): Train/Test Simülasyonu
from random import sample

egitim_verisi = sample(kitaplar, 5)
test_verisi = sample(kitaplar, 2)
test1 = []

for eleman in egitim_verisi:
    test1.append(eleman["satis"])

test1_ortalam = mean(test1)
test1_sonuc = []

for eleman in test_verisi:
    if eleman["satis"] > test1_ortalam:
        test1_sonuc.append(eleman["isim"])

print("Yaptığımız test sonucu satış ortalamasının üstünde satış yapan kitaplar: ", test1_sonuc)

