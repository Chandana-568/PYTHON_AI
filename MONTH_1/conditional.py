# conditional statements
a = int(input("enter number: "))
if a>20:
    print("yes good to go!")
else:
    print("sorry you are not fit for further steps")

a = int(input("enter number: "))
if a % 2 == 0:
    print("it is even")
else:
    print("it is odd")


a = int(input("enter number: "))
if a==0:
    print("number is zero")
elif a > 0:
    print("number is positive")
else:
    print("number is negative")


amount = int(input("enter total amount: "))

if amount >=5000:
    print("eligible for discount of 10%")
    print("enter payment mode: ")
    mode=input("A-cash B-card C-UPI")
    if mode=="B":
        print("discount  applied")
    elif mode =="A" or mode =="C":
        print("not elifigible for disount")
elif (amount>0) and (amount <5000):
    print("sorry not eligible to vote")
else:
    print("hey, shop first")


    
1

n = int(input("enter a number : "))
if n > 0:
    print("number is positive")

2
n = int(input("enter a number : "))
if n < 0:
    print("number is negative")

3
age=int(input("enter your age : "))
if age > 18:
    print("you are eligible")

4
n = int(input("enter a number : "))
if n%5==0:
    print("number is divisible by 5 ")


5
n = int(input("enter a number: "))
if n < 0 :
    n = n * -1
print("positive number: ", n)


amt = int(input("enter amount: "))
if amt > 1000:
    amt = amt - (amt *0.10)
    print("discount applied")
print("Final amount : ", amt)

a = int(input("enter number 1 : "))
b = int(input("enter number 2 : "))

if b > a :
    a = b
    print("replaced:", a)

marks= int(input("enter your marks: "))
if marks < 35:
#     marks +=5
#     print("Updated marks: ", marks)

amount = int(input("enter amount: "))
if amount < 500:
    amount += 50
    print("final amount: ", amount)

speed = int(input("enter vehicle speed: "))
if speed > 80:
    speed = 80
    print("move in 80 only", speed)

++++++++++++++++++++++++++++++++++++++++++++++++++++++
##########################################################+

IF-else statment

num = int(input("enter a number: "))
if num >= 35:
    print("pass")
else:
    print("fail")

a = int(input("enter number 1: "))
b = int(input("enter number 2: "))
if a < b:
    print(a)
else:
    print(b)

a = int(input("enter number a: "))
b= int(input("enter number b: "))
if a == b:
    print("they are equal")
else:
    print("they are different")

alpha = input("enter a letter: ").lower()
vowels = 'aeiou'
if(alpha in vowels):
    print('yes it is vowels')
else:
    print('it is consonant')



letter = input("enter a letter: ")
if letter.isupper():
    print("uppecase letter")
else:
    print("lower case leter")

num = int(input("enter a number: "))
if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both")
else:
    print("not divisible by both")


current_balance = 5000
withdraw = int(input("enter amount to withdraw: "))
if withdraw > current_balance:
    print("insufficient balance")
else:
    print("you can with draw")

year = int(input("enter a year: "))
if year % 400 == 0 or (year % 4 == 0  and year % 100 != 0):
    print("leap year")
else:
    print("not a leap year")