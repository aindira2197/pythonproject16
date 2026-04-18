def soz_top(matn):
    matn = matn.lower()
    sozlar = {}
    for belgi in matn:
        if belgi.isalpha():
            if belgi in sozlar:
                sozlar[belgi] += 1
            else:
                sozlar[belgi] = 1
    return sozlar

def soz_chiqar(kam, sozlar):
    soz_toplam = sum(sozlar.values())
    for soz, miqdor in sozlar.items():
        if miqdor >= kam:
            print(f"{soz}: {miqdor} marta ({miqdor / soz_toplam * 100:.2f}%))")

def asosiy():
    matn = input("Matn kiriting: ")
    sozlar = soz_top(matn)
    kam = int(input("Kamida qancha marta ishlatilgan sozlar ko'rsatilsin? "))
    soz_chiqar(kam, sozlar)
    savol = input("Boshqa matn kiritingmi? (ha/yo'q): ")
    if savol.lower() == "ha":
        asosiy()
    else:
        print("Dastur tugadi")

asosiy()

def test_sozi():
    matn = "hello world, this is python"
    sozlar = soz_top(matn)
    print(sozlar)

def test_sozi_chiqar():
    matn = "hello world, this is python"
    sozlar = soz_top(matn)
    kam = 1
    soz_chiqar(kam, sozlar)

test_sozi()
test_sozi_chiqar()