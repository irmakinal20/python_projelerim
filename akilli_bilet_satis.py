# AKILLİ ETKİNLİK BİLET SATIŞ SİSTEMİ

# ETKİNLİK BİLGİLERİ
etkinlikler = ["Rock Konseri", "Tiyatro Gösterisi", "Teknoloji Zirvesi"]
fiyatlar = [850, 450, 600]
kontenjanlar = [40, 25, 60]
yas_sinirlari = [18, 12, 15]

vip_katsayilari = (1.8,)

# KULLANICI BİLGİLERİ
ad = input("Adınız ve soyadınız: ")
yas = int(input("Yaşınız: "))
ogrenci_bilgisi = input("Öğrenci misiniz? Evet/Hayır: ")
butce = float(input("Bütçeniz (TL): "))

ogrenci_bilgisi = ogrenci_bilgisi.lower()
ogrenci_mi = ogrenci_bilgisi == "evet"

# KULLANICI BİLGİLERİ KONTROLÜ
if yas <= 0:
    print("Geçersiz bir yaş girdiniz.")
elif butce < 0:
    print("Bütçeniz negatif olamaz.")
elif ogrenci_bilgisi != "evet" and ogrenci_bilgisi != "hayır":
    print("Öğrenci bilgisi evet veya hayır olmalı.")
else:
    # ETKİNLİK SEÇİMİ
    print("\n===== ETKİNLİKLER =====")
    print("1-", etkinlikler[0], "-", fiyatlar[0], "TL")
    print("2-", etkinlikler[1], "-", fiyatlar[1], "TL")
    print("3-", etkinlikler[2], "-", fiyatlar[2], "TL")

    secim = int(input("Katılmak istediğiniz etkinliği seçiniz (1-3): "))

    if secim < 1 or secim > 3:
        print("Hatalı seçim yaptınız.")
    else:
        indeks = secim - 1

        etkinlik_adi = etkinlikler[indeks]
        indirimsiz_fiyat = fiyatlar[indeks]
        kontenjan = kontenjanlar[indeks]
        minimum_yas = yas_sinirlari[indeks]

        print(f"Seçilen etkinlik: {etkinlik_adi}")
        print(f"Kontenjan: {kontenjan}")
        print(f"Yaş sınırı: {minimum_yas}")

        # YAŞ SINIRI KONTROLÜ
        if yas < minimum_yas:
            print("HATA: Bu etkinliğe katılmak için")
            print(f"en az {minimum_yas} yaşında olmalısınız.")
        else:
            # BİLET TÜRÜNÜ BELİRLEME
            print("\n==== BİLET TÜRLERİ ====")
            print(f"1-Standart Bilet: {indirimsiz_fiyat} TL")
            print(f"2-VIP Bilet: {indirimsiz_fiyat * vip_katsayilari[0]} TL")

            bilet_secimi = int(input("Bilet türünü seçiniz (1-2): "))

            if bilet_secimi == 1:
                bilet_türü = "Standart Bilet"
                birim_fiyat = indirimsiz_fiyat
            elif bilet_secimi == 2:
                bilet_türü = "VIP Bilet"
                birim_fiyat = indirimsiz_fiyat * vip_katsayilari[0]
            else:
                print("Geçersiz bilet türü seçtiniz.")
                exit()

            # BİLET ADEDİ VE KONTENJAN KONTROLÜ
            adet = int(input("Kaç adet bilet almak istiyorsunuz? "))

            if adet < 1:
                print("Bilet adedi en az 1 olmalı.")
            elif adet > 4:
                print("Bilet adedi en fazla 4 olmalı.")
            elif adet > kontenjan:
                print("Yeterli kontenjan kalmadı.")
                print(f"Mevcut kontenjan: {kontenjan}")
            else:
                # ARA TOPLAM
                ara_toplam = birim_fiyat * adet

                # ÖĞRENCİ İNDİRİMİ HESAPLAMA (Standart biletler için geçerli)
                if ogrenci_mi and bilet_türü == "Standart Bilet":
                    ogrenci_indirimi = ara_toplam * 0.15
                else:
                    ogrenci_indirimi = 0.0

                indirim_sonrasi = ara_toplam - ogrenci_indirimi

                # EK ALIŞVERİŞ İNDİRİMİ
                if indirim_sonrasi >= 2000:
                    ek_indirim_orani = 0.10
                elif indirim_sonrasi >= 1000:
                    ek_indirim_orani = 0.05
                else:
                    ek_indirim_orani = 0.0

                ek_indirim = indirim_sonrasi * ek_indirim_orani
                toplam_tutar = indirim_sonrasi - ek_indirim

                print("\n**** ÖDEME BİLGİLERİ ****")
                print(f"Ara Toplam: {ara_toplam:.2f} TL")
                print(f"Öğrenci İndirimi: {ogrenci_indirimi:.2f} TL")
                print(f"İndirim Sonrası: {indirim_sonrasi:.2f} TL")
                print(f"Ek İndirim Oranı: %{ek_indirim_orani * 100:.0f}")
                print(f"Ödenecek Tutar: {toplam_tutar:.2f} TL")

                # KULLANICI BÜTÇESİNİ KONTROL ETME
                if butce < toplam_tutar:
                    print("\nÖdeme başarısız.")
                    print(f"Bütçeniz: {butce:.2f} TL")
                    print(f"Eksik Tutar: {toplam_tutar - butce:.2f} TL")
                else:
                    kalan_butce = butce - toplam_tutar
                    kalan_kontenjan = kontenjan - adet

                    # Doğru liste ismine güncelleme yapılıyor
                    kontenjanlar[indeks] = kalan_kontenjan

                    if butce == toplam_tutar:
                        print(f"\nBütçeniz tam olarak yeterli ({butce:.2f} TL).")
                    else:
                        print("\nÖdeme başarılı.")
                        print(f"Kalan Bütçeniz: {kalan_butce:.2f} TL")

                    # SİPARİŞ SÖZLÜĞÜ VE BİLET FİŞİ (Başarılı ödeme bloğu içinde)
                    siparis = {
                        "musteri": ad,
                        "etkinlik": etkinlik_adi,
                        "bilet_türü": bilet_türü,
                        "bilet_adet": adet,
                        "ara_toplam": ara_toplam,
                        "ogrenci_indirimi": ogrenci_indirimi,
                        "ek_indirim": ek_indirim,
                        "toplam_tutar": toplam_tutar,
                        "kalan_butce": kalan_butce,
                        "kalan_kontenjan": kalan_kontenjan
                    }

                    # BİLET FİŞİ ÇIKTISI
                    print("\n******* BİLET FİŞİ *******")
                    print("Müşteri:", siparis['musteri'])
                    print("Etkinlik:", siparis['etkinlik'])
                    print("Bilet Türü:", siparis['bilet_türü'])
                    print("Bilet Adedi:", siparis['bilet_adet'])
                    print(f"Ara Toplam: {siparis['ara_toplam']:.2f} TL")
                    print(f"Öğrenci İndirimi: {siparis['ogrenci_indirimi']:.2f} TL")
                    print(f"Ek İndirim: {siparis['ek_indirim']:.2f} TL")
                    print(f"TOPLAM: {siparis['toplam_tutar']:.2f} TL")
                    print(f"Kalan Bütçe: {siparis['kalan_butce']:.2f} TL")
                    print(f"Kalan Kontenjan: {siparis['kalan_kontenjan']}")
                    print("\nSiparişiniz başarıyla tamamlandı.")
                    print("********************************")