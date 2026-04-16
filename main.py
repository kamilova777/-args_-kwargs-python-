def summa(*sonlar):
    """Kiritilgan sonlar yig'indisini hisoblaydigan funksiya"""
    yigindi = 0
    for son in sonlar:
        return sum(sonlar)


# print(summa(1,2)

def summa(x, y, *sonlar):
    """Kiritilgan sonlar yig'indisini hisoblaydigan funksiya"""
    return x + y + sum(sonlar)


# print(summa(2,3,4))
def avto_info(kompaniya, model, **malumotlar):
    """Avto haqidagi ma'lumotlarni lug'at ko'rinishdia qaytaruvchi funksiya"""
    malumotlar['kompaniya'] = kompaniya
    malumotlar['model'] = model
    return malumotlar


avto1 = avto_info("GM", "malibu", rang='qora', yil=2018)
avto2 = avto_info("Kia", "K5", rang='qizil', narh=35000)

print(avto2)
print(avto1)


# Amaliyot

# 1-masala

def kopaytiradigan_function(*sonlar):
    kopaytirma = 1
    for son in sonlar:
        kopaytirma = kopaytirma * son
    return kopaytirma


print(kopaytiradigan_function(4, 3, 2, 1))


# 2-masala

def talabalar_malumoti(ism, familiya, **malumotlar):
    malumotlar["ism"] = ism
    malumotlar["familiya"] = familiya
    return malumotlar


talaba1 = talabalar_malumoti("Maftuna", "Kamilova", yosh=15)
talaba2 = talabalar_malumoti("Diyora", "Baxtiyarova")

print(talaba1)
print(talaba2)
