# 11.Ask for a number. Print 'Even' if divisible by 2, otherwise 'Odd'
num= int(input("Eded daxil edin"))
if num%2==0 :
    print("Eded cutdur")
else :
    print("Eded tekdir")


# 12.Ask for a score (0-100). Print 'Pass' if score >= 60, otherwise 'Fail'.
point=int(input("Balinizi daxil edin(0-100)"))
if point>=60 :
    print("Kecdin")
else:
    print("Kesildin")


# 13.Ask for a score. Print grade: A(90+), B(80+), C(70+), D(60+), F(below 60).
point=int(input("Balinizi daxil edin(0-100)"))
if point>90:
    print("A")
elif point>80:
    print("B")
elif point>70:
    print("C")
elif point>60:
    print("D")
elif point<60:
    print("F")

# 14.Ask for a number. Print whether it is Positive, Negative, or Zero.
num= int(input("Eded daxil edin"))
if num>0:
    print("Positive")
elif num<0:
    print("Negative")
elif num==0:
    print("Zero")


# 15.Ask for the user's age. Print 'You can vote!' if age >= 18, otherwise 'Too young to vote.'??
age= int(input("Yasinizi daxil edin"))
if age>18:
    print("You can vote")
else :
    print("Too young to vote")


# 16.Ask for 3 numbers. Find and print the largest using if/elif/else (no built-in max()).
num1= int(input("Eded daxil edin"))
num2= int(input("Eded daxil edin"))
num3= int(input("Eded daxil edin"))
if num1>num2 and num1>num3:
    print("MAX",num1)
elif num2>num1 and num2>num3:
    print("MAX",num2)
elif num3>num1 and num3>num2:
    print("MAX",num3)


# 17.Ask for a month number (1-12). Print the season: Spring(3-5), Summer(6-8), Fall(9-11), Winter(12,1,2).
month= int(input("Necencii aydayiq daxil edin"))
if 3<month<5 :
    print("Spring")
elif 6<month<9 :
    print("Summer")
elif 9<month<11 :
    print("Fall")
elif month==12 or month==2 or month==1  :
    print("Winter")
else:
    print("Bele ay yoxdur")


# 18.Cinema ticket prices: adult(18+)=$15, teen(13-17)=$10, child(under 13)=$7. Ask age, print price
age=int(input("Yasinizi daxil edin"))
if age>18:
    print("$15")
elif 13>age>17:
    print("$10")
elif age<13:
    print("$7")


# 19.Store a username and password. Ask user to input both. Print 'Access Granted' or 'Access Denied'.
username="sevgi_bayramli"
password=2005
user=input("Istifadeci adini daxil edin")
pas=int(input("Parolunuzu daxil edin"))
if username==user and password==pas:
    print("Xos geldiniz")
else:
    ("Yeniden cehd edin")


# 20.Ask for 3 side lengths. Check if they form a valid triangle (sum of any two sides > third).
a=int(input("Ucbucagin 1. terefini daxil edin"))
b=int(input("Ucbucagin 2. terefini daxil edin"))
c=int(input("Ucbucagin 3. terefini daxil edin"))
if a+b>c and a+c>b and b+c>a :
    print("Ucbucaq quruldu")
else:
    print("Bele ucbucaq qurmaq mumkun deyil")



#21. Ask for a year. A leap year is divisible by 4, except centuries unless divisible by 400.
# sertini anlamadim tam olaraq


# 22.Ask for BMI. Categories: Underweight(<18.5), Normal(18.5-24.9), Overweight(25-29.9), Obese(30+).
weight= int(input("Cekinizi daxil edin"))
if weight<18.5:
    print("Underweight")
elif 18.5<weight<24.9 :
    print("Normal weight")
elif 25<weight<29.9 :
    print("Overweight")
elif weight>30 :
    print("Obese")   

