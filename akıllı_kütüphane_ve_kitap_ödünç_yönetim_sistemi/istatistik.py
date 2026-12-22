
from collections import Counter


def istatistikleri_goster(kutuphane):

    kitaplar = kutuphane.kitaplar
    uyeler = kutuphane.uyeler

    toplam_farkli = len(kitaplar)

    toplam_kopya = sum(
        kitap.toplam_adet for kitap in kitaplar
    )

    mevcut_kopya = sum(
        kitap.mevcut_adet for kitap in kitaplar
    )

    oduncteki_kopya = toplam_kopya - mevcut_kopya

    aktif_uyeler = sum(
        1 for uye in uyeler if uye.odunc_kitaplar
    )

    # Kategorilere göre kitap sayısı
    kategoriler = Counter()

    for kitap in kitaplar:
        kategoriler[kitap.kategori] += kitap.toplam_adet

    # En çok ödünç alınan kitap
    kitap_sayilari = Counter()

    for islem in kutuphane.odunc_islemleri.values():
        kitap_sayilari[islem["kitap_id"]] += 1

    # En aktif üye
    uye_sayilari = Counter()

    for uye in uyeler:
        uye_sayilari[uye.uye_id] = uye.toplam_odunc_alma

    print("\n========== KÜTÜPHANE İSTATİSTİKLERİ ==========")

    print("Toplam farklı kitap:", toplam_farkli)
    print("Toplam kitap kopyası:", toplam_kopya)
    print("Mevcut kitap kopyası:", mevcut_kopya)
    print("Ödünç verilen kitap kopyası:", oduncteki_kopya)

    print("Toplam üye sayısı:", len(uyeler))
    print("Şu anda kitap ödünç alan üye:", aktif_uyeler)

    if kategoriler:
        en_cok_kategori = kategoriler.most_common(1)[0][0]
        print("En çok kitap bulunan kategori:", en_cok_kategori)
    else:
        print("En çok kitap bulunan kategori: Veri yok")

    if kitap_sayilari:

        en_cok_kitap_id = kitap_sayilari.most_common(1)[0][0]
        kitap = kutuphane.kitap_bul(en_cok_kitap_id)

        print("En çok ödünç alınan kitap:", kitap.kitap_adi)

    else:
        print("En çok ödünç alınan kitap: Veri yok")

    if uye_sayilari and max(uye_sayilari.values()) > 0:

        en_aktif_id = uye_sayilari.most_common(1)[0][0]
        uye = kutuphane.uye_bul(en_aktif_id)

        print("En aktif üye:", uye.ad_soyad)

    else:
        print("En aktif üye: Henüz ödünç işlemi yok")

    if toplam_kopya > 0:
        yuzde = (oduncteki_kopya / toplam_kopya) * 100
    else:
        yuzde = 0

    print(f"Ödünçteki kitapların oranı: %{yuzde:.2f}")

    print("==============================================")
