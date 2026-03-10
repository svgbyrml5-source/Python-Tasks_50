# 1.Write a program that prints 'Hello, World!' to the screen.
print("Hello World")

# 2.Ask the user for their name and print: 'Hello, [name]! Welcome to Python.'
name= input("Adinizi daxil edin")
print("Hello", name)

# 3.Ask for the user's birth year and calculate their current age. Display the result.
date= int(input("please inserr your birth year"))
print(2026-date)

# 4.Declare variables: name (str), age (int), height (float), is_student (bool). Print the type of each.
name="Sevgi"
age=20
height=1.62
student=True
print(type(name))
print(type(age))
print(type(height))
print(type(student))

# 5.Ask for a number as text input. Convert it to int, float. Print all three versions with their types.
num= input("reqem daxil edin")
int1=int(num)
float1=float(num)
print(type(int1))
print(type(float1))
print(type(num))

# 6.Store 3 item prices in variables. Calculate and display the total with a formatted receipt.
book=30
pen=20
rul=10
print("Book-",book, "Pen-",pen, "Rul-",rul)
print("Sum=", book+pen+rul)


#7.Ask for length and width. Calculate and print the area and perimeter of the rectangle.
length=int(input("Duzbucaqlinin uzunlugun daxil edin"))
width=int(input("Duzbucaqlinin enini daxil edin"))
print("Sahe=",length*width )
print("Perimetr=",(length+width)*2 )

# 8.Ask the user for a Celsius temperature. Convert it to Fahrenheit using the formula F = C × 9/5 + 32.
t=int(input("Temperaturu daxil edin C ile"))
convertor= (t*9/5)+32
print(convertor)

# 9.Store two values in x and y. Swap them without using a third variable. Print before and after.
x = 20
y = 10
print(f"Əvvəl: x = {x}, y = {y}")
x, y = y, x
print(f"Sonra: x = {x}, y = {y}")

# 10.Ask for weight (kg) and height (m). Calculate BMI = weight / height². Print the result.
weight=int(input("Cekinizi daxil edin kq ile"))
height=int(input("Boyunuzu daxil edin kq ile"))
BMI = weight / height**2
print(BMI)
