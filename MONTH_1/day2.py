Arithmetic operators

a=10
b=20
print("addition: ", a+b)
print("subtraction: ", a-b)
print("multiply: ", a*b)
print("division: ", a/b)
print("Floor Division: ", a//b)
print("Exponentiation: ", a**b)
print("modulus: ", a%b)

print("hello " + "rupa")
print(10+20.33)
print("10 " * 0)

 SIMPLE INTEREST PROGRAM
principal= int(input("enter principal amount : "))
rate= float(input("enter rate  : "))
time= int(input("enter time in years : "))

SI= (principal * rate * time ) / 100

print("simple interest: ", SI)


TOTAL BILL AMOUNT WITH GST

price=float(input("enter product price: "))
quantity=float(input("enter product quantity: "))

total_price = price * quantity

gst = total_price * 18/100

final_amount = total_price + gst 

print("TOtal price: ", total_price)
print("gst: ", gst)
print("final amount: ", final_amount)

*****************************************************
COMPARSION OPERATOR
a= 10
b=10
print("equal to ", a==b)
print("not equal to ", a != b)
print("grater than ", a>b)
print("lesser tan ",a<b)
print("grater than or equal too ",a>=b)
print("lesser than or equal too ",a<=b)


current = int(input("enter your current bank account balance= "))
balance = 2000

print(current > balance)

LOGICAL OPREATOR 

AND
# print((10>5) and (50<100) and ("hii" == "hii") and (1==10))

age = int(input("enter age: "))
has_id = True
print((age>18) and (has_id == True))


OR LOGICAL OPERATOR

print((20>90) or (20>100))

marks = int(input("enter marks: "))
print((marks>=40) or (marks >= 35))

is_logged = False
print(not is_logged)

ASSINGNMENT opertaor

x = 25
print(x)
x += 1
print(x)

msg = "hello"
msg += ">>>>>>>>!"
print(msg)


member ship 

student = ["chandana" ,"deepak" , "hegde"]
print("dhruva" in student)

allowed_users = ["admin" , "managers" , "staff"]
user = input("enter u=your role : ")
print(user in allowed_users)

blocked_user = ["user1", "user2", "user3"]
user_id=input("enter your user id : ")
print(user_id not in blocked_user)

identity

a= 10.2222222222234
b=a
print( a is b)

a = 10
b = 20 
print( a is not b)


