sayilar = [1,3,5,7,9,12,19,21]

# 1: sayilar listesini while ile ekrana yazdırın.

# 2: Başlangıç ve bitiş değerlerini kullanıcıdan alıp aradaki tüm
#    tek sayıları ekrana yazdırın.
# 3: 1-100 arasındaki sayıları azalan şekilde yazdırın.
# 4: Kullanıcıdan alacağınız 5 sayıyı ekranda sıralı bir şekilde
#    yazdırın.
# 5: Kullanıcıdan alacağınız sınırsız ürün bilgisini urunler listesi içinde saklayınız.
#    ** ürün sayısını kullanıcıya sorun.
#    ** dictionary listesi yapısı (name, price) şeklinde olsun.
#    ** ürün ekleme işlemi bittiğinde ürünleri ekranda while ile listeleyin.
# 6- Sayilar listesindeki hangi sayılar 3'ün katıdır ?
# 7- Sayilar listesinde sayıların toplamı kaçtır ?
# 8- Sayilar listesindeki tek sayıların karesini alınız.
# 9-Şehirlerden hangileri en fazla 5 karakterlidir ?
sehirler = ['sakarya','istanbul','ankara','izmir','rize']
urunler = [
    {'name':'samsung S6', 'price': '3000' },
    {'name':'samsung S7', 'price': '4000' },
    {'name':'samsung S8', 'price': '5000' },
    {'name':'samsung S9', 'price': '6000' },
    {'name':'samsung S10', 'price': '7000' }
]

# 10- Ürünlerin fiyatları toplamı nedir ?
# 11- Ürünlerden fiyatı en fazla 5000 olan ürünleri gösteriniz ?



#1
i = 0
while i < len(sayilar):
    print(sayilar[i])
    i += 1

#2
baslangic2 = int(input("Başlangıç sayısı giriniz: "))
bitis2 = int(input("Bitiş sayısı giriniz: "))

for i in range(baslangic2, bitis2):
    if i % 2 == 1:
        print(i)
        i += 1
    else:
        continue


#3
yaz3 = []
for i in range(1,101):
    yaz3.append(str(i))
    i += 1
print(yaz3[::-1])


#4
usrIn4 = input("Boşluklarla ayrılmış şekilde 5 sayı giriniz: ")
sayilar4 = [int(x) for x in usrIn4.split()]
print(sorted(sayilar4))


#5
usrInUrun = int(input("Kaç ürün gireceksiniz: "))
urunler5 = {}
for i in range(usrInUrun):
    isim = input("Ürünün ismi: ")
    urunler5[isim] = float(input("Ürünün fiyatı: "))



cift5 = list(urunler5.items())
i = 0
while i < usrInUrun:
    print(cift5[i])
    i += 1


#6
for i6 in sayilar:
    if i6 % 3 == 0:
     print(i6)
    else:
      continue



#7
toplam7 = 0
for i7 in sayilar:
    toplam7 += i7
print(toplam7)

#8
for i8 in sayilar:
    if i8 % 2 == 1:
        print(i8**2)
    else:
        continue
#9
for i9 in sehirler:
    if len(i9) <= 5:
        print(i9)
    else:
        continue
#10
toplam10 = 0
for i10 in urunler:
    toplam10 += int(i10['price'])
print(toplam10)

#11
for i11 in urunler:
    if int(i11['price']) <= 5000:
        print(i11)
    else:
        continue

   