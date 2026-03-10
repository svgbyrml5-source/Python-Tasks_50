# 29.Ask for a number N. Use a for loop to print numbers from 1 to N.
num=int(input("Eded daxil edin"))
for i in range(1, num+1):
    print(i)


# 30.Ask for a number. Print its multiplication table from 1 to 10 using a for loop.
num=int(input("Eded daxil edin"))
for i in range(1, 11):
    a=i*num
    print(a)


# 31.Ask for N. Use a for loop to calculate and print the sum of all numbers from 1 to N.
num=int(input("Eded daxil edin"))
sum=0
for i in range(1, num+1):
    sum=sum+i
print(sum)



# 32.Ask for a number. Print countdown from N down to 0 using range() with a step of -1.
num=int(input("Eded daxil edin"))
for i in range(num, -1, -1):
    print(i, end=" ")



# 33.Ask for a number N. Print N lines of increasing stars: *, **, ***, ...
num=int(input("Eded daxil edin"))
for i in range(1, num+1):
    print("*"*i)


# 34.Print numbers 1-50. Replace multiples of 3 with 'Fizz', of 5 with 'Buzz', both with 'FizzBuzz'
for i in range(1, 51):
    if i%15==0:
        print("FizzBuzz")
    elif  i%3==0:
        print("Fizz")
    elif i%5==0:
        print("Buzz")



# 35.Ask for N. Calculate N! (N factorial) using a for loop. e.g., 5! = 120.
num=int(input("Eded daxil edin"))
a=1
for i in range(1, num+1):
    a=a*i
print(a)


# 36.Ask for a multi-digit number. Use a for loop over str(n) to sum its individual digits
num = input("Eded daxil edin")
s = 0
for i in str(num):
    s = s + int(i)
print(s)



# 37.Ask for a number. Use a for loop to check if it's prime. Print 'Prime' or 'Not Prime'.
num = int(input("Eded daxil edin"))
for i in range(2, num):
    if num==0:
        print("Ne sade ne murekkebdir")
    elif num%i==0:
        print("Murekkebdir")
        break
else:
    print("Sadedir")



# 38.Ask for odd N. Print a diamond shape made of stars using nested for loops.

# 39.Use a while loop to print numbers from 1 to 10.
a=0
while a<10:
    a=a+1
    print(a)