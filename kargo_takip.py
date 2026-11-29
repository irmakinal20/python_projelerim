# AKILLI KARGO TAKİP VE ÜCRET HESAPLAMA SİSTEMİ#

kargolar = []

# KARGO ÜCRETLERİNİ HESAPLAMA


def kargo_ucreti_hesapla(agirlik, sehir):

    if agirlik <= 2:
        ucret = 80
    elif agirlik <= 5:
        ucret = 120
    elif agirlik <= 10:
        ucret = 180
    else:
        ucret = 250

    sehir = sehir.lower()

    if sehir == "istanbul":
        ucret += 30
    elif sehir == "ankara":
        ucret += 20
    elif sehir == "izmir":
        ucret += 25
    else:
        ucret += 40

    return ucret


# KARGO OLUŞTURMA
def kargo_olustur():
    gonderici = input("Gönderen Kişi: ")
    alici = input("Alıcı Kişi: ")
    sehir = input("Gönderilecek Şehir: ")
    agirlik = float(input("Ağırlık(kg): "))

    if agirlik <= 0:
        print("Ağırlık sıfırdan büyük olmalı. ")
        return

    kargo_numarası = len(kargolar) + 1

    ucret = kargo_ucreti_hesapla(agirlik, sehir)

    yeni_kargo = {
        "kargo_no": kargo_numarası,
        "gonderici": gonderici,
        "alici": alici,
        "sehir": sehir,
        "agirlik": agirlik,
        "ucret": ucret,
        "durum": "Hazırlanıyor",
    }
    kargolar.append(yeni_kargo)

    print("Kargo numarası: ", kargo_numarası)
    print("Ödenecek Tutar: ", ucret, "TL")


# KARGO LİSTELEME
def kargo_bilgilerini_goster(kargo):
    print("Kargo no: ", kargo["kargo_no"])
    print("Gönderen Kişi: ", kargo["gonderici"])
    print("Alıcı Kişi: ", kargo["alici"])
    print("Gönderilecek Şehir: ", kargo["sehir"])
    print("Ağırlık: ", kargo["agirlik"])
    print("Ücret: ", kargo["ucret"])
    print("Mevcut Durum: ", kargo["durum"])


def kargolari_listele():
    print("\n****KARGOLAR****")

    if len(kargolar) == 0:
        print("Henüz kayıtlı kargo bulunmuyor. ")
        return

    for kargo in kargolar:
        kargo_bilgilerini_goster(kargo)


# KARGO SORGULAMA
def kargo_sorgula():
    numara = int(input("Kargo Numarası Giriniz: "))
    for kargo in kargolar:
        if kargo["kargo_no"] == numara:
            kargo_bilgilerini_goster(kargo)
            return

    print("Kargo bulunamadı. ")


# KARGO DURUM GÜNCELLEME
def durum_guncelle():
    numara = int(input("Kargo Numarası Giriniz:"))
    for kargo in kargolar:
        if kargo["kargo_no"] == numara:

            print("\n1.Hazırlanıyor")
            print("2.Yola Çıktı")
            print("3.Dağıtımda")
            print("4.Teslim edildi")

            secim = input("Yeni durum seçiniz: ")

            if secim == "1":
                kargo["durum"] = "Hazırlanıyor"

            elif secim == "2":
                kargo["durum"] = "Yola Çıktı"

            elif secim == "3":
                kargo["durum"] = "Dağıtımda"

            elif secim == "4":
                kargo["durum"] = "Teslim edildi"

            else:
                print("Geçersiz Seçim Girdiniz. ")
                return

            print("Kargo Durumu Güncellendi. ")
            return

    print("Kargo Bulunamadı. ")


# TOPLAM KAZANÇ HESABI
def toplam_kazanc():
    toplam = 0
    for kargo in kargolar:
        toplam += kargo["ucret"]

    print("Toplam kargo sayısı: ", len(kargolar))
    print("Kazanılan toplam tutar: ", toplam, "TL")


# ANA MENÜ
def ana_menu():
    while True:
        print("*********\nKARGO TAKİP SİSTEMİ********")
        print("1.Yeni kargo oluştur")
        print("2.Kargoları Listele")
        print("3.Kargo Sorgula")
        print("4.Kargo Durumunu Güncelle")
        print("5.Toplam Kazancı Görüntüle")
        print("6.Çıkış")

        secim = input("Seçiminiz:")

        if secim == "1":
            kargo_olustur()

        elif secim == "2":
            kargolari_listele()

        elif secim == "3":
            kargo_sorgula()

        elif secim == "4":
            durum_guncelle()

        elif secim == "5":
            toplam_kazanc()

        elif secim == "6":
            print("Programdan çıkılıyor.")
            break

        else:
            print("Geçersiz seçim yaptınız.")


ana_menu()






























































































































