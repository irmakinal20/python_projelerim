
from kutuphane import Kutuphane
from istatistik import istatistikleri_goster


def menu_goster():

    print("\n========== KÜTÜPHANE YÖNETİM SİSTEMİ ==========")

    print("1. Yeni kitap ekle")
    print("2. Kitapları listele")
    print("3. Kitap ara")
    print("4. Kitap bilgilerini güncelle")
    print("5. Kitap sil")
    print("6. Yeni üye kaydet")
    print("7. Üyeleri listele")
    print("8. Kitap ödünç ver")
    print("9. Kitap iade al")
    print("10. Ödünç alınan kitapları listele")
    print("11. Kütüphane istatistikleri")
    print("12. En aktif üyeyi göster")
    print("0. Çıkış")

    print("================================================")


def main():

    kutuphane = Kutuphane()

    while True:

        menu_goster()

        try:
            secim = int(input("Seçiminiz: "))

        except ValueError:
            print("Lütfen geçerli bir sayı girin.")
            continue

        if secim == 1:
            kutuphane.kitap_ekle()

        elif secim == 2:
            kutuphane.kitaplari_listele()

        elif secim == 3:
            kutuphane.kitap_ara()

        elif secim == 4:
            kutuphane.kitap_guncelle()

        elif secim == 5:
            kutuphane.kitap_sil()

        elif secim == 6:
            kutuphane.uye_ekle()

        elif secim == 7:
            kutuphane.uyeleri_listele()

        elif secim == 8:
            kutuphane.kitap_odunc_ver()

        elif secim == 9:
            kutuphane.kitap_iade_al()

        elif secim == 10:
            kutuphane.odunc_kitaplari_listele()

        elif secim == 11:
            istatistikleri_goster(kutuphane)

        elif secim == 12:

            if not kutuphane.uyeler:
                print("Henüz kayıtlı üye bulunmuyor.")

            else:
                en_aktif = max(
                    kutuphane.uyeler,
                    key=lambda uye: uye.toplam_odunc_alma
                )

                print("En aktif üye:", en_aktif.ad_soyad)
                print("Toplam ödünç alma:", en_aktif.toplam_odunc_alma)

        elif secim == 0:
            print("Kütüphane sistemi kapatılıyor...")
            break

        else:
            print("Geçersiz seçim. Tekrar deneyin.")


if __name__ == "__main__":
    main()
