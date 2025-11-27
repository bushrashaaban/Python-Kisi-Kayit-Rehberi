print("Hoş geldiniz. Bu program ile kişi bilgilerini kaydedip arayabilirsiniz")
print("Lütfen 25 kişinin bilgilerini giriniz \n")

iller = ["adana", "adıyaman", "afyonkarahisar", "ağrı", "aksaray", "amasya", "ankara", "antalya", "ardahan", "artvin", "aydın", "balıkesir",
         "bartın", "batman", "bayburt", "bilecik", "bingöl", "bitlis", "bolu", "burdur", "bursa", "çanakkale", "çankırı", "çorum", "denizli",
         "diyarbakır", "düzce", "edirne", "elazığ", "erzincan", "erzurum", "eskişehir", "gaziantep", "giresun", "gümüşhane", "hakkâri", "hatay",
         "ığdır", "ısparta", "istanbul", "izmir", "kahramanmaraş", "karabük", "karaman", "kars", "kastamonu", "kayseri", "kırıkale", "kırklareli",
         "kırşehir", "kilis", "kocaeli", "konya", "kütahya", "malatya", "manisa", "mardin", "mersin", "muğla", "muş", "nevşehir", "niğde", "ordu",
         "osmaniye", "rize", "sakarya", "samsun", "şanlıurfa", "siirt", "sinop", "şırnak", "sivas", "tekirdağ", "tokat", "trabzon", "tunceli", "uşak",
         "van", "yalova", "yozgat", "zonguldak"]

girilenKayitlar = []
telefonlar = []

sayac = 1
dosya = open("kisiler.txt", "w", encoding="utf-8")

while sayac <= 25:
    print("\n" + str(sayac) + ". kişi bilgileri")

    ad=input("Ad giriniz (sadece harf): ")
    while not ad.isalpha():
        print("Hatalı giriş. Ad sadece harflerden oluşabilir.")
        ad = input("Ad giriniz: ")

    soyad = input("Soyad giriniz (sadece harf): ")
    while not soyad.isalpha():
        print("Hatalı giriş. Soyad sadece harflerden oluşabilir.")
        soyad = input("Soyad giriniz: ")

    telefon = input("Telefon numarası 05 ile başlamalı ve 11 haneli olmalı")
    while telefon in telefonlar or not (telefon.startswith("05") and len(telefon) == 11 and telefon.isnumeric()):
        if telefon in telefonlar:
            print("Bu telefon numarası daha önce girilmiştir.")
        else:
            print("Hatalı iriş. Telefon numarası 05 ile başlamalı ve 11 haneli olmalı.")

        telefon = input("Telefon numarasını tekrar giriniz: ")

    dogumYeri = input("Doğum yeri (Türkiyedeki bir il)")
    while not dogumYeri.lower() in iller:
        print("Lütfen geçerli bir il giriniz: ")
        dogumYeri = input("Doğum yeri tekrar giriniz: ")

    yeniKayit = ad + "," + soyad + "," + telefon + "," + dogumYeri

    if yeniKayit in girilenKayitlar:
        print("Bu kişi daha önce girilmiştir. Lütfen farklı bir kişi giriniz. ")
        continue

    girilenKayitlar.append(yeniKayit)
    telefonlar.append(telefon)
    dosya.write(yeniKayit + "\n")
    sayac += 1
dosya.close()
print("\n 25 kişi başarıyla kaydedildi")

#aramak
devam = "e"
while devam. lower() == "e":
    print("\n şimdi kayıtlı kişilerde arama yapabilirsiniz.")
    print("1 ad arama")
    print("2 soyad arama")
    print("3 telefon numarası arama")
    print("4 doğum yeri arama")

    secim = input("Lütfen bir seçenek giriniz (1-4): ")
    while secim not in ["1","2","3","4"]:
        print("Hatalı seçim.")
        secim = input("Bir seçenek giriniz (1-4): ")

    if secim == "1":
        kriter = input("aramak istediğiniz ad veya ad parçası: ").lower()
        alan= 0
    elif secim == "2":
        kriter = input("aramak istediğiniz soyad veya soyad parçası").lower()
        alan = 1
    elif secim == "3":
        kriter = input("aramak istediğiniz telefon numarası: ")
        while not kriter.isnumeric():
            print("Telefon numarası sadece rakamlardan oluşmalı.")
            kriter = input("Tekrar giriniz: ")
        alan = 2
    else:
        kriter = input("aramak istediğiniz doğum yeri: ").lower()
        alan = 3

    dosya = open("kisiler.txt", "r", encoding="utf-8")
    satirlar = dosya.readlines()
    dosya.close()

    bulunan= []

    for satir in satirlar:
        satir = satir.strip()
        parcalar = satir.split(",")
        if len(parcalar) == 4:
            deger = parcalar[alan].lower()
            if kriter in deger:
                bulunan.append(satir)

    print("\n Toplam", len(bulunan), "kayıt bulundu")
    if bulunan:
        for kayit in bulunan:
            print(kayit)
    else:
        print("aramanıza uygun kayıt bulunamadı.")

    devam = input("\n yeni bir arama yapmak ister misiniz (e/h): ")

print("\n program sona erdi")
