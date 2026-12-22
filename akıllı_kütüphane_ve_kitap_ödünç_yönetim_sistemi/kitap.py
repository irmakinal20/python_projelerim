class Kitap:
    def __init__(self, kitap_id, kitap_adi, yazar, kategori, yayin_yili, toplam_adet, mevcut_adet):
     self.kitap_id = kitap_id
     self.kitap_adi = kitap_adi
     self.yazar = yazar
     self.kategori = kategori
     self.yayin_yili = yayin_yili
     self.toplam_adet = toplam_adet
     self.mevcut_adet = mevcut_adet

    def bilgileri_goster(self):
       print("Kitap ıd:",self.kitap_id)
       print("Kitap Adı:",self.kitap_adi)
       print("Yazar:",self.yazar)
       print("Kategori:",self.kategori)
       print("Yayın Yılı:",self.yayin_yili)
       print("Toplam Adet:",self.toplam_adet)
       print("Mevcut Adet:",self.mevcut_adet)

       if self.mevcut_adet == 0:
         print("Ödünç verilemez.")
       else:
          print("Ödünç verilebilir.")



      