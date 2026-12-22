
def tam_sayi_al(mesaj, minimum=None):

    while True:
        try:
            sayi = int(input(mesaj))

            if minimum is not None and sayi < minimum:
                print(f"Değer en az {minimum} olmalıdır.")
                continue

            return sayi

        except ValueError:
            print("Lütfen geçerli bir tam sayı girin.")


def metin_al(mesaj):

    while True:
        metin = input(mesaj).strip()

        if metin == "":
            print("Bu alan boş bırakılamaz.")
        else:
            return metin


def onay_al(mesaj):

    while True:
        cevap = input(mesaj).strip().lower()

        if cevap == "e":
            return True

        elif cevap == "h":
            return False

        else:
            print("Lütfen E veya H girin.")
