#Soru: Girilen bir sayının asal olup olmadığını bulun.

#Asal sayılar yalnızca 1'e ve kendisine bölünür.

usrSayi = int(input("Bir sayı giriniz: "))



if usrSayi > 1:
    for i in range(2,usrSayi):
     if usrSayi % i == 0:
        print("Girdiğiniz sayı asal DEĞİLDİR.")
        break
    else:
     print("Girdiğiniz sayı ASALDIR.")
else:
  print("Girdiğiniz sayı asal DEĞİLDİR.")