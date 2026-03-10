# 23.Ask for income and credit score. Loan approved if income>50000 AND credit>700, else denied.
income=int(input("Gelirinizi daxil edin"))
credit=int(input("Kredit borcunuzu daxil edin"))
if income>50000 and  credit>700 :
    print("Kredit tesdiq olunur")
else:
    print("Redd edildi")

# 24.If temp>30: suggest AC. If temp is 20-30: 'Comfortable'. If temp<20: suggest heater.
temp=int(input("Temperaturu daxil edin"))
if temp>30:
    print("AC")
elif 20<temp<30 :
    print("Comfortable")
elif temp<20 :
    print("Heater")


# 25.Height must be >= 120cm. If under 18, must have parent. Ask for both and give result.
h=int(input("Boyunuzu daxil edin sm ile"))
age=int(input("Yasinizi daxil edin sm ile"))
if h>120:
    if age<18:
        print("Valideyinden sorus")


# 26.Hiring requires: age 22-45 AND (degree='CS' OR experience>=5). Ask and print result.
age=int(input("Yasinizi daxil edin"))
d=input("Derecenizi daxil edin ")
exp=int(input("tecrube ilinizi daxil edin "))
if 22>age>45 and d=="CS" or exp>=5:
    print("Qebul olundunuz")
else:
    print("Yeniden cehd edin")


# 27.Orders over $100: free. Under $100 + member: $3. Under $100 + not member: $7. Calculate shipping.
price=int(input("Musterinin alis veris meblegini daxil edin"))
member=input("uzvdurse 1 deyilse 0 yazin")
if price>100:
    print("free")
elif price<100 and member==1:
    print("$3")
elif price<100 and member==0:
    print("$7")


# 28.Ask player1 and player2 their choice. Determine winner using nested if/elif logic.
p1 = input("1 ni sec (das, kağız, qayçı): ")
p2 = input("1 ni sec (daş, kağız, qayçı): ")
if p1 == p2:
    print("Hec-hece!")
elif p1 == "daş":
    if p2 == "qayçı":
        print("1-ci oyuncu qazandi")
    else:
        print("2-ci oyuncu qazandi")
elif p1 == "kağız":
    if p2 == "daş":
        print("1-ci oyuncu qazandi")
    else:
        print("2-ci oyuncu qazandi")
elif p1 == "qayçı":
    if p2 == "kağız":
        print("1-ci oyuncu qazandi")
    else:
        print("2-ci oyuncu qazandi")
else:
    print("Yanlis secim")