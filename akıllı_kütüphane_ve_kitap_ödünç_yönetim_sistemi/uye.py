class Uye:
    def __init__(self, uye_id, ad_soyad, yas, tel_no):
     self.uye_id = uye_id
     self.ad_soyad = ad_soyad
     self.yas = yas
     self.tel_no = tel_no

     self.odunc_kitaplar = []
     self.toplam_odunc_alma = 0

    def bilgileri_goster(self):
        print("Üye ID:",self.uye_id)
        print("Ad Soyad:", self.ad_soyad)
        print("Yaş:",self.yas)
        print("Telefon Numarası:",self.tel_no)
        print("Şuan ödünç alınan kitap sayısı:",len(self.odunc_kitaplar))
        print("Toplam ödünç alma sayısı:",self.toplam_odunc_alma)



        