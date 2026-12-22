
from kitap import Kitap
from uye import Uye
from yardimci import tam_sayi_al, metin_al, onay_al


class Kutuphane:

    def __init__(self):

        self.kitaplar = []
        self.uyeler = []
        self.odunc_islemleri = {}

        self.son_islem_id = 0

    # ID ile kitap bulma
    def kitap_bul(self, kitap_id):

        for kitap in self.kitaplar:
            if kitap.kitap_id == kitap_id:
                return kitap

        return None

    # ID ile üye bulma
    def uye_bul(self, uye_id):

        for uye in self.uyeler:
            if uye.uye_id == uye_id:
                return uye

        return None

    # Yeni kitap ekleme
    def kitap_ekle(self):

        print("\n--- YENİ KİTAP EKLE ---")

        kitap_id = tam_sayi_al("Kitap ID: ", 1)

        if self.kitap_bul(kitap_id):
            print("Bu ID zaten kullanılıyor.")
            return

        kitap_adi = metin_al("Kitap adı: ")
        yazar = metin_al("Yazar: ")
        kategori = metin_al("Kategori: ")

        yayin_yili = tam_sayi_al("Yayın yılı: ", 1)
        toplam_adet = tam_sayi_al("Toplam adet: ", 0)

        kitap = Kitap(
            kitap_id,
            kitap_adi,
            yazar,
            kategori,
            yayin_yili,
            toplam_adet,
            toplam_adet
        )

        self.kitaplar.append(kitap)

        print("Kitap başarıyla eklendi.")

    # Kitapları listeleme
    def kitaplari_listele(self):

        if not self.kitaplar:
            print("Kütüphanede kayıtlı kitap bulunmuyor.")
            return

        for kitap in self.kitaplar:
            kitap.bilgileri_goster()

    # Kitap arama
    def kitap_ara(self):

        aranan = metin_al("Kitap adı, yazar veya kategori: ").casefold()

        bulundu = False

        for kitap in self.kitaplar:

            if (aranan in kitap.kitap_adi.casefold()
                or aranan in kitap.yazar.casefold()
                or aranan in kitap.kategori.casefold()):

                kitap.bilgileri_goster()
                bulundu = True

        if not bulundu:
            print("Aradığınız kitap bulunamadı.")

    # Kitap güncelleme
    def kitap_guncelle(self):

        kitap_id = tam_sayi_al("Güncellenecek kitap ID: ", 1)

        kitap = self.kitap_bul(kitap_id)

        if kitap is None:
            print("Kitap bulunamadı.")
            return

        kitap.bilgileri_goster()

        print("\n1. Kitap adı")
        print("2. Yazar")
        print("3. Kategori")
        print("4. Yayın yılı")
        print("5. Toplam stok")

        secim = tam_sayi_al("Seçiminiz: ", 1)

        if secim == 1:
            kitap.kitap_adi = metin_al("Yeni kitap adı: ")

        elif secim == 2:
            kitap.yazar = metin_al("Yeni yazar: ")

        elif secim == 3:
            kitap.kategori = metin_al("Yeni kategori: ")

        elif secim == 4:
            kitap.yayin_yili = tam_sayi_al("Yeni yayın yılı: ", 1)

        elif secim == 5:

            yeni_toplam = tam_sayi_al("Yeni toplam stok: ", 0)

            oduncteki = kitap.toplam_adet - kitap.mevcut_adet

            if yeni_toplam < oduncteki:
                print("Yeni stok, ödünçteki kitap sayısından az olamaz.")
                return

            kitap.toplam_adet = yeni_toplam
            kitap.mevcut_adet = yeni_toplam - oduncteki

        else:
            print("Geçersiz seçim.")
            return

        print("Kitap bilgileri güncellendi.")

    # Kitap silme
    def kitap_sil(self):

        kitap_id = tam_sayi_al("Silinecek kitap ID: ", 1)

        kitap = self.kitap_bul(kitap_id)

        if kitap is None:
            print("Kitap bulunamadı.")
            return

        if kitap.mevcut_adet != kitap.toplam_adet:
            print("Ödünçte kitabı bulunan kayıt silinemez.")
            return

        if onay_al("Kitabı silmek istiyor musunuz? (E/H): "):

            self.kitaplar.remove(kitap)
            print("Kitap silindi.")

        else:
            print("Silme işlemi iptal edildi.")

    # Yeni üye kaydetme
    def uye_ekle(self):

        print("\n--- YENİ ÜYE KAYDI ---")

        uye_id = tam_sayi_al("Üye ID: ", 1)

        if self.uye_bul(uye_id):
            print("Bu ID zaten kullanılıyor.")
            return

        ad_soyad = metin_al("Ad soyad: ")
        yas = tam_sayi_al("Yaş: ", 12)
        telefon = metin_al("Telefon: ")

        uye = Uye(uye_id, ad_soyad, yas, telefon)

        self.uyeler.append(uye)

        print("Üye başarıyla kaydedildi.")

    # Üyeleri listeleme
    def uyeleri_listele(self):

        if not self.uyeler:
            print("Kayıtlı üye bulunmuyor.")
            return

        for uye in self.uyeler:
            uye.bilgileri_goster()

    # Kitap ödünç verme
    def kitap_odunc_ver(self):

        print("\n--- KİTAP ÖDÜNÇ VERME ---")

        uye_id = tam_sayi_al("Üye ID: ", 1)
        uye = self.uye_bul(uye_id)

        if uye is None:
            print("Üye bulunamadı.")
            return

        kitap_id = tam_sayi_al("Kitap ID: ", 1)
        kitap = self.kitap_bul(kitap_id)

        if kitap is None:
            print("Kitap bulunamadı.")
            return

        if kitap.mevcut_adet <= 0:
            print("Bu kitap şu anda mevcut değil.")
            return

        if len(uye.odunc_kitaplar) >= 3:
            print("Bir üye en fazla 3 kitap alabilir.")
            return

        if kitap_id in uye.odunc_kitaplar:
            print("Üye bu kitaptan zaten ödünç almış.")
            return

        # Ödünç işlemini gerçekleştir
        kitap.mevcut_adet -= 1
        uye.odunc_kitaplar.append(kitap_id)
        uye.toplam_odunc_alma += 1

        self.son_islem_id += 1

        self.odunc_islemleri[self.son_islem_id] = {
            "uye_id": uye_id,
            "kitap_id": kitap_id,
            "aktif": True
        }

        print("Kitap başarıyla ödünç verildi.")

    # Kitap iade alma
    def kitap_iade_al(self):

        print("\n--- KİTAP İADE ALMA ---")

        uye_id = tam_sayi_al("Üye ID: ", 1)
        uye = self.uye_bul(uye_id)

        if uye is None:
            print("Üye bulunamadı.")
            return

        kitap_id = tam_sayi_al("Kitap ID: ", 1)

        if kitap_id not in uye.odunc_kitaplar:
            print("Bu üye söz konusu kitabı ödünç almamış.")
            return

        kitap = self.kitap_bul(kitap_id)

        if kitap is None:
            print("Kitap kaydı bulunamadı.")
            return

        # Aktif ödünç kaydını bul
        aktif_kayit = None

        for islem_id, islem in self.odunc_islemleri.items():

            if (islem["uye_id"] == uye_id
                and islem["kitap_id"] == kitap_id
                and islem["aktif"]):

                aktif_kayit = islem
                break

        if aktif_kayit is None:
            print("Aktif ödünç kaydı bulunamadı.")
            return

        aktif_kayit["aktif"] = False

        kitap.mevcut_adet += 1
        uye.odunc_kitaplar.remove(kitap_id)

        print("Kitap başarıyla iade alındı.")

    # Ödünç alınan kitapları listeleme
    def odunc_kitaplari_listele(self):

        bulundu = False

        print("\n--- ÖDÜNÇTEKİ KİTAPLAR ---")

        for islem in self.odunc_islemleri.values():

            if islem["aktif"]:

                uye = self.uye_bul(islem["uye_id"])
                kitap = self.kitap_bul(islem["kitap_id"])

                if uye is not None and kitap is not None:

                    print("Üye:", uye.ad_soyad)
                    print("Kitap:", kitap.kitap_adi)
                    print("-------------------------")

                    bulundu = True

        if not bulundu:
            print("Şu anda ödünç verilmiş kitap bulunmuyor.")
