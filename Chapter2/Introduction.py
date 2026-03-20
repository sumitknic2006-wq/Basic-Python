# food = "samosa"
# age = 25
# area = 5.34
# name = "sumit"
# print("Data type of variable name is:",type(food))
# print("Data type of variable name is:",type(age))
# print("Data type of variable name is:",type(area))

# program to take age input and print value entered and its data type
# age = input("Enter your age: " )
# print("Value enterd is: ",age)
# print("Data type is: ",type(age))

# Keywords
# sweet = "gulabjamun"
# and = "badmintal"  #koi variable ke jagah per keyword nahi lete hai. Agar lete hai to error de dega.

# input two numbers print sum.
# num1 = int(input("Enter the value of num1:")) #input() method user se input leta hai string me.
# num2 = int(input("Enter the vale of num2:"))
# sum = num1+num2
# print("sum of the two value is:",sum)

# Modified the program to find the average of two numbers insted of the sum.
# num1 = int(input("enter the value of num1:"))
# num2 = int(input("enter the value of num2"))
# avg = (num1+num2)/2
# print("avg of the two value:",avg)

#Type Conversion:- means changing one data type to another
# Implicit conversion(Automatic)
# x = 5 #int
# y = 2.5  #float
# z = x+y #python converts int into float.
# print("z of the value is:",z)
# print ("data type of the z is:",type(z))

# Explicit conversion(manual)
# x = "10"
# y = int(x) #str into int
# print(y+5) #output: 15

#Q. Take a number as input, convert to the float, and print the original and converted value with data types.
# num1 = input("enter the value of num1:")
# num2 = float(num1)
# print("original of the value :", num1, "Data type:", type(num1))
# print("converted of the value:", num2, "Data type:", type(num2))

# OPerator
# Arithematic operator
# x=10
# y=5
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)
# print(x%y)
# print(x**y)

# Comparision operater
# x=5
# y=3
# print(x==y)
# print(x!=y)
# print(x>y)
# print(x>=y)
# print(x<=y)
# print(x<y)

# Logical operator
# x=8
# y=5
# print("And Operator Result ",x>y and x<y)#False
# print("Or Operator Result ",x>y or x<y)#True
# print("Not Operator Result ",not(x>y))#False

# Assignment Operator
# a=2
# b=3
# a=a+6
# a+=6
# print(a)

#Q. write a program that two numbers and prints.
# a = 30
# b = 20
# print("sum of the two value is:",a+b)
# print("difference of the two value is:",a-b)
# print("product of the two value is:",a*b)
 
#Q. Take in celsius and print its equivalent in fahrenheit and kelvin.
# celsius = int(input("enter the value of celsius:"))
# fahrenheit = (celsius*9/5)+32
# kelvin = celsius+273.15
# print("Equivalent of fahrenheit of the value is:",fahrenheit)
# print("kelvin of the value is:",kelvin)

#Q. Write a program that takes total bill amount and number of friend as input 
# calculate how much each persion will pay
# totalAmount = int(input("Enter of  the total amount of bill:"))
# friend = int(input("enter of the number of friend:"))
# print("Each persion will pay: ",totalAmount/friend) 
