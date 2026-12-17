# # conditional statements
# a = int(input("enter number: "))
# if a>20:
#     print("yes good to go!")
# else:
#     print("sorry you are not fit for further steps")

# a = int(input("enter number: "))
# if a % 2 == 0:
#     print("it is even")
# else:
#     print("it is odd")


# a = int(input("enter number: "))
# if a==0:
#     print("number is zero")
# elif a > 0:
#     print("number is positive")
# else:
#     print("number is negative")


# amount = int(input("enter total amount: "))

# if amount >=5000:
#     print("eligible for discount of 10%")
#     print("enter payment mode: ")
#     mode=input("A-cash B-card C-UPI")
#     if mode=="B":
#         print("discount  applied")
#     elif mode =="A" or mode =="C":
#         print("not elifigible for disount")
# elif (amount>0) and (amount <5000):
#     print("sorry not eligible to vote")
# else:
#     print("hey, shop first")


    
# 1

# n = int(input("enter a number : "))
# if n > 0:
#     print("number is positive")

# 2
# n = int(input("enter a number : "))
# if n < 0:
#     print("number is negative")

# 3
# age=int(input("enter your age : "))
# if age > 18:
#     print("you are eligible")

# 4
# n = int(input("enter a number : "))
# if n%5==0:
#     print("number is divisible by 5 ")


# 5
# n = int(input("enter a number: "))
# if n < 0 :
#     n = n * -1
# print("positive number: ", n)


# amt = int(input("enter amount: "))
# if amt > 1000:
#     amt = amt - (amt *0.10)
#     print("discount applied")
# print("Final amount : ", amt)

# a = int(input("enter number 1 : "))
# b = int(input("enter number 2 : "))

# if b > a :
#     a = b
#     print("replaced:", a)

# marks= int(input("enter your marks: "))
# if marks < 35:
# #     marks +=5
# #     print("Updated marks: ", marks)

# amount = int(input("enter amount: "))
# if amount < 500:
#     amount += 50
#     print("final amount: ", amount)

# speed = int(input("enter vehicle speed: "))
# if speed > 80:
#     speed = 80
#     print("move in 80 only", speed)

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++
# ##########################################################+

# IF-else statment

# num = int(input("enter a number: "))
# if num >= 35:
#     print("pass")
# else:
#     print("fail")

# a = int(input("enter number 1: "))
# b = int(input("enter number 2: "))
# if a < b:
#     print(a)
# else:
#     print(b)

# a = int(input("enter number a: "))
# b= int(input("enter number b: "))
# if a == b:
#     print("they are equal")
# else:
#     print("they are different")

# alpha = input("enter a letter: ").lower()
# vowels = 'aeiou'
# if(alpha in vowels):
#     print('yes it is vowels')
# else:
#     print('it is consonant')



# letter = input("enter a letter: ")
# if letter.isupper():
#     print("uppecase letter")
# else:
#     print("lower case leter")

# num = int(input("enter a number: "))
# if num % 3 == 0 and num % 5 == 0:
#     print("Divisible by both")
# else:
#     print("not divisible by both")


# current_balance = 5000
# withdraw = int(input("enter amount to withdraw: "))
# if withdraw > current_balance:
#     print("insufficient balance")
# else:
#     print("you can with draw")

# year = int(input("enter a year: "))
# if year % 400 == 0 or (year % 4 == 0  and year % 100 != 0):
#     print("leap year")
# else:
#     print("not a leap year")


# num = int(input("enter a number: "))
# if num > 0 :
#     print("it is positive")
# elif num < 0:
#     print("it is negative")
# else:
#     print("zero")

# a= int(input("enter number a : "))
# b = int(input("enter number b : "))

# if a > b :
#     print("first number is greater")
# elif a < b:
#     print("first number is smaller ")
# else:
#     print("both are equal")

# age= int(input("enter number a : "))

# if age >= 0 and age <= 12:
#     print("child")
# elif age < 0:
#     print("cannot take negative values as age")
# elif age >= 13 and age <= 17:
#     print("teenager")
# elif age >=18 and age <= 59:
#     print("adult")
# else:
#     print("senior")

# marks = int(input("enter your marks: "))
# if marks < 0 or marks > 100:
#     print("marks not valid enter valid marks")
# elif marks <=59:
#     print("F")
# elif marks <=69:
#     print("D")
# elif marks <=79:
#     print("C")
# elif marks <=89:
#     print("B")
# else:
#     print("A")


# temp = int(input("enter temperature: "))
# if temp <= 20:
#     print("cold")
# elif temp <= 30:
#     print("warm")
# else:
#     print("very hot")

# color = input("enter the color : ").lower()
# if color == 'red':
#     print("stop")
# elif color == "yellow":
#     print("wait")
# elif color == 'green':
#     print("go")
# else:
#     print("invalid operations")


# day = int(input("enter number between 1 -  7: "))
# if day == 1:
#     print("monday")
# elif day == 2:
#     print("tuesday")
# elif day == 3:
#     print("wednesday")
# elif day == 4:
#     print("thursday")
# elif day == 5:
#     print("friday")
# elif day == 6:
#     print("saturday")
# elif day == 7:
#     print("sunday")
# else:
#     print("invalid number")


# text = input("enter single character/ digit / symbol")

# if text.isupper():
#     print("it is upper case")

# elif text.islower():
#     print("it is lower case")
# elif text.isdigit():
#     print("it s number")
# else:
#     print("it is a symbol")

# num = int(input("enter a number: "))
# if num % 3 ==0 and num %5 ==0:
#     print("FizzBuzz")
# elif num % 3 == 0:
#     print("Fizz")
# elif num % 5 == 0:
#     print("Buzz")
# else:
#     print(str(num))


# num = int(input("enter a number: "))
# if num > 0 and num % 2 ==0:
#     print("Positive and Even")
# elif num < 0:
#     print("Not Positive")
# else:
#     print("Positive and Odd")


# a = int(input("enter a number 1: "))
# b = int(input("enter a number 2: "))
# c = int(input("enter a number 3: "))

# if a > b:
#     if a > c:
#         print(a,' is the largest')
#     else:
#         print(c," is the largest")
# else:
#     if b > c:
#         print(b, "is the largest")
#     else:
#         print(c," is the largest")

# a = int(input("enter a number 1: "))
# b = int(input("enter a number 2: "))
# c = int(input("enter a number 3: "))

# if a < b:
#     if a < c:
#         print(a,' is the largest')
#     else:
#         print(c," is the largest")
# else:
#     if b < c:
#         print(b, "is the largest")
#     else:
#         print(c," is the largest")


# age = int(input("enter your age: "))
# if age >= 18:
#     passed = input("did you pass the test (yes/no): ").lower()
#     if passed == "yes":
#         print("eligible for driving licence")
#     else:
#         print("driving test has not passed")
# else:
#     print("not eligible for driving due to age")


# correct_username = "admin"
# correct_password = "12345"

# username = input("enter your username: ")
# password =input("enter your password: ")

# if username == correct_username:
#     if password == correct_password:
#         print("Login Successful")
#     else:
#         print("Incorrect password")
# else:
#     print("incorrect username")

# balance = 5000
# withdraw = int(input("enter amount to with draw: "))
# if withdraw >0:
#     if withdraw <= balance:
#         print("Withdrawal Successful")
#     else:
#         print("Insufficient Balance")
# else:
#     print("Invalid Withdrawal Amount")


# attendance = int(input("enter your attendance: "))
# assignment = int(input("enter your assessment marks:  "))
# if attendance >= 75:
#     if assignment >= 40:
#         print("you can appear for exam")
#     else:
#         print("assignment marks is not up to the mark")
# else:
#     print("Not eligible due to attendance")


# percent= int(input("enter your percentage: "))
# family_income = int(input("enter your family income: "))
# if percent >=80:
#     if family_income < 300000:
#         print("Eligible for scholarship")
#     else:
#         print("Income criteria not satisfied")
# else:
#     print("Not eligible due to marks")


member = input("are you a member(yes/no): ").lower
purchase = 2000
if member == 'yes':
    if purchase >= 2000:
        print("applied 20 percent discount ")
    else:
        print("applied 10 percent discount")
else:
    print("no discount")

    a = int(input("Enter side 1: "))
b = int(input("Enter side 2: "))
c = int(input("Enter side 3: "))

if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print("Equilateral Triangle")
    else:
        if a == b or b == c or a == c:
            print("Isosceles Triangle")
        else:
            print("Scalene Triangle")
else:
    print("Invalid Triangle")