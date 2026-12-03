# 1- Kullanıcıdan isim, yaş ve eğitim bilgilerini isteyip ehliyet alabilme 
#    durumunu kontrol ediniz. Ehliyet alma koşulu en az 18 ve eğitim durumu 
#    lise ya da üniversite olmalıdır. 
# 2- Bir öğrencinin 2 yazılı bir sözlü notunu alıp hesaplanan ortalamaya göre
#    not aralığına karşılık gelen not bilgisini yazdırınız.
# 3- Trafiğe çıkış tarihi alınan bir aracın servis zamanını aşağıdaki bilgilere
#    göre hesaplayınız.
#    1. Bakım => 1. yıl     
#    2. Bakım => 2. yıl      
#    3. Bakım => 3. yıl     
#    ** Süre hesabını alınan gün, ay, yıl bilgisine göre gün bazlı hesaplayınız..
#    *** datetime modülünü kullanmanız gerekiyor.  
#    (simdi) - (2018/8/1) => gün
from datetime import datetime


#1:
usr = input("İsminizi giriniz: ").lower().strip().capitalize()
usrAge = int(input("Yaşınızı giriniz: "))
usrEdu = input("Eğitim durumunuzu giriniz: ").lower().strip()

if usrAge >=18:
    if usrEdu == "lise" or usrEdu == "üniversite" or usrEdu == "universite":
        print(f"{usr} ehliyet alabilir.")
    elif usrEdu == "ortaokul" or usrEdu == "ilkokul":
        print(f"{usr} ehliyet alamaz. Eğitim durumunuz yetersiz.")
    else:
        print("Geçersiz bir eğitim durumu girdiniz.")
else:
    print(f"{usr} ehliyet alamaz. Yaşınız yetersiz.")



#2:
yazili1 = float(input("1. yazılı notunuzu giriniz: "))
yazili2 = float(input("2. yazılı notunuzu giriniz: "))
sozlu = float(input("Sözlü notunuzu giriniz: "))
ort = (yazili1 + yazili2 + sozlu) / 3
if ort >= 90:
    print(f"Ortalamanız: {ort} - Notunuz: AA")
elif ort >= 85:
    print(f"Ortalamanız: {ort} - Notunuz: BA")
elif ort >= 80:
    print(f"Ortalamanız: {ort} - Notunuz: BB")
elif ort >= 75:
    print(f"Ortalamanız: {ort} - Notunuz: CB")
elif ort >= 70:
    print(f"Ortalamanız: {ort} - Notunuz: CC")
elif ort >= 65:
    print(f"Ortalamanız: {ort} - Notunuz: DC")
elif ort >= 60:
    print(f"Ortalamanız: {ort} - Notunuz: DD")
elif ort >= 50:
    print(f"Ortalamanız: {ort} - Notunuz: FD")
elif ort < 50:
    print(f" KALDINIZ. Ortalamanız: {ort} - Notunuz: FF")

#3:
dateCikis = input("Aracın trafiğe çıkış tarihini giriniz (GG/AA/YYYY): ").strip()
dateCikis = dateCikis.replace("-", "/").replace(".", "/")
dateCikis = datetime.strptime(dateCikis, "%d/%m/%Y").date()
dateSimdi = datetime.now().date()
fark = dateSimdi - dateCikis
print(fark.days // 365)


if fark.days // 365 == 1:
    print("1. bakım zamanı geldi.")
elif fark.days // 365 == 2:
        print("2. bakım zamanı geldi.")
elif fark.days // 365 == 3:
        print("3. bakım zamanı geldi.")
elif fark.days // 365 > 3:
        print("Bakım zamanları geçti.")
else:
        print("Bakım zamanı gelmedi.")


    