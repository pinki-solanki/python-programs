# print("hello world")
# print(5)
# print(12*5)
# print("hey! i am pinki solanki \"good girl\"\ni am studing in second year")
# print("hey",6,7,sep="~")
# print("hey",7,5,end="009\n")
# print("pinki soalnki")
# a = 1
# a1 = 9
# print(a + a1)
# a2 = 5
# print(a + a1 + a2)
# b = "pinki solanki"
# print(b) 
# print("the type of b is",type(b))
# # day 7
# a = 5
# b = 6
# print("the value of",a, "+", 3,"is:", a+b)
# print("the value of",a, "-", 3,"is:", a-b)
# print("the value of",a, "*", 3,"is:", a*b)
# print("the value of",a, "/", 3,"is:", a/b)
# #type casting (day of 9)

# c = 1.9
# d = 8
# print(c + d)
# print(int(c) + int(d)) #string ko intiger me change karne ke liye

# #user input(day 10)

# a = input("enter your firrst number:")
# b = input("enter your second number:")
# print(a + b) # this is the concatination 
# print(int(a) + int(b)) # yha a or b int me change huve hai
# name = "pinki"
# print(name[0])

# # string slicing (day 12)

# name = "pinki,solanki"
# print(name[0:5]) # including 0 but not 5
# print(len(name))
# print(name[:4])
# print(name[:])
# print(name[:5])
# print(len(name))
# print(name[0:-3])
# print(name[-2:-1]) #13-2,13-1 =[11:12]

# # string methods (day 13)

# a = "pinki"
# print(a.upper())
# print(a.lower())
# print(a.replace("pinki","solanki"))
# print(a.capitalize())
# B = "pinki pinki pinki"
# print(B.count("pinki"))
# print(B.endswith("s"))
# print(B.endswith("i"))
# print(B.find("pinki"))
# str1 = "     "  # space hone par tru return krega or space na hone par false. 
# print(str1.isspace())

# # swapcase means(lowercase ko upper me or upper ko lowercase me.)
# str2 = "I Am a Good Girl"
# print(str2.swapcase())

# str3 = "i AM pINKI sOLANKI."
# print(str3.swapcase())

# str4 = "I Am a Good Girl"
# print(str4.title()) # first ke sare words ko kepital karne ke liye "title" use hota hai

#  day  14 ( if else , elif)

# day 15 (Excersice) wishing according to tume like good morning , good evening 

# day 17 (loops)

# colors = ["red","yello","blue","green"]
# for color in colors:
#  print(color)
#  for i in color:
#   print(i)

# for k in range(1, 10):
#  print(k)

# for k in range(1,11,3):
#  print(k)

# celsius = 30
# fahrenheit = (celsius*9/5)+32

# print("celsius:",celsius)
# print("fahrenheit:",fahrenheit)

# marks = [ 80,70,45,34,40]
# total = sum(marks)
# average = total/5
# print("student marks:",marks)
# print("total  marks :",total)
# print("average  marks :",average)

username = "admin"
password = 1234

# def add(a,b):
#     return a+b
# def subtract(a,b):
#     return a-b
# def multiply(a,b):
#     return a*b
# def divide(a,b):
#     if b==0:
#         return "cannot divide by zero"
#     return a/b
# print("addition:",add(20,10))
# print("subtraction:",subtract(20,10))
# print("multiplication:",multiply(20,10))
# print("division:",divide(20,10))

# def calculate_marks(m1 , m2 , m3 ):
#     total = m1 + m2 + m3 
#     percentage = total/3

#     print("total marks:",total)
#     print("total percentage:",percentage)

# calculate_marks(70,60,50) 

balance = 10000
def withdraw(amount):
    global balance

    if amount<=0:
        print("invalid amount")
    elif amount<=balance:
        balance = balance - amount
        print("wiyhdraw successful")
        print("remaning balance:",balance)
    else:
        print("insufficient balance")

withdraw(100000)       

          

