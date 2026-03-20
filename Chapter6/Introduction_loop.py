# INTRODUCTION TO LOOP:-
#        In python, loops are used to repeat a block of codes multi[ples times.

# While loop and for loop

# While Loop:-
#      A while loop runs as long as a condition is true.
# Syntax:-  while condition:
#             #block of code

# print the name 5 times
# num = 1
# while num<=5:
#     print("Sumit Kumar")
#     num = num + 1
# print("Now we are out of the while loop")

# Q. Write a puthon program to print numbers from 1 to 10 using while loops.
# num = 1
# while num<=10:
#     print(num)
#     num = num + 1
# print ("Question complete")

# Q.Write a program to print numbers from 10 down to using a while loop.
# num = 10
# while (num>=1):
#     print(num)
#     num = num - 1
# print ("Question complete")

# Q.Write a program to print all even numbers 1 and 50 using a while loop.
# num = 1
# while(num<=50):
#     if(num%2 == 0):
#         print(num)
#     num = num + 1

# Q.Write a program that prints the sum of first n natural numbers.
# for example, if n = 5, then output should be 1+2+3+4+5 = 15.
# num = int(input("Enter your  number:"))
# sum = 0
# while(num>=1):
#     sum = sum+num
#     num = num-1
#     print("sum = ",sum)
#     print("num = ",num)

# Q. Write a program to print this pattern using a while loop:
# num = 1
# while(num<=4):
#     print("*" * num)
#     num = num+1

# Q.Saumya wants to print he name 5 times , but each time with a number in front
# of it. Write a program using a while loop that prints:
# num = 1
# while(num<=5):
#     print(num,".Sumit Kumar") 
#     num = num+1

# Q.Write a program to print the multiplication table of any number using a while loop.
# num = int(input("Enter your num"))
# i = 1
# while(i<=10):
#     print(num,"*",i,"=",num*i )
#     i = i+1

# For Loop:- 
#.    A for loop is used to iterate (go through) sequence like lists, tuples,or string.
# Syntax:- for element in sequence:
#            #code blocks
# Example:-
# foodList = ["mango","apple","pizza"]
# for item in foodList:
#     print(item)
# collegeTuple = ("NIT-DELHI","ABES","BBU","IIT-D","IIT-H")
# for eachItem in collegeTuple:
#     print("college visited by Sumit ",eachItem)

# for Loop with range():-
#.       The range() function generates a sequence of numbers. It is used with loops.
# Syntax:- range( start,stop,step)
# start means begining number(default = 0), # stop means end limits(excluded), 
# # step mens increament value(default = 1)

# Example:
# for item in range(1,8,1):
#     print(item)  # 1,2,3,4,5,6,7

# for item in range(2,8,2):
#     print(item)  # 2,4,6

# Q.Write a program using for and range() to all even numbers betwwen 1 and 20.
# for item in range(2,21,2):
#     print(item)

# BREAK, CONTINUE, AND PASS:-
# Break Statement:-
#         The break statement stops the loop immediatly when it is encountered.
# Example:-
# for num in range(1,10):
#     if num == 5:
#         break
#     print(num)  

# Continue Statement:-
# for num in range(1,10):
#     if num == 5:
#         continue
#     print(num)  

# Pass Statement:-
      # The pass does nothing - it's used to placeholder when you want to keep a block empty.
# Example:-
# for i in range(5):    # pass means future code is go here

# Q. Write a program to print numbers from 1 to 50, but print "Saumya Singh"
# instead of numbers that are multiples of 5.
# Example Output: 1 2 3 4 Saumya Singh 6 7 8 9 Saumya Singh …
# a = 51
# i = 1
# for i in range(i ,51):
#       if(i%5 == 0):
#             print("Saumya Singh",end = " ")
#       else:
#             print(i,end = " ")   

# Q. Write a program to print the square of each number from 1 to 10 using a for
# loop.
# Example Output: 1 4 9 16 25 36 49 64 81 100  
# i = 1
# for i in range(i,11):
#       c = i*i
#       print(c,end = " ")

# Q.. Write a program that prints the multiplication table of any number entered by
# the user using a for loop.
# Example Output:
# Enter number: 6
# 6 x 1 = 6
# 6 x 2 = 12
# ...
# 6 x 10 = 60
#sol:-
# n = int(input("Enter your number of n:"))
# i = 1
# for i in range(i,11):
#       val = n * i
      
#       print(n, "*", i, "=", val)

# Q. Write a program that prints all numbers from 100 to 1 using for and range().
# Hint:Use a negative step: range(100, 0,-1)
# for item in range(100,0,-1):
#       print(item)

# Q. Saumya wants to print her username five times in uppercase letters.
# Write a program to print:
# SAUMYA1SINGH
# SAUMYA1SINGH
# SAUMYA1SINGH
# SAUMYA1SINGH
# SAUMYA1SINGH
# Hint:
# Use a simple for loop and .upper() method.
# i = 1
# username = "saumya1singh"
# for item in range(i,6,1):   # range(5)
#       print(username.upper())

# Q. You are given a list of Saumya’s favorite foods. Write a Python program to
# print each food item using a for loop.
# Saumya = ["Panner", "Cauliflower", "Brinjal", "Lichi"]
# for Saumya in range(0,4,1):
#       print(Saumya[item])

# Q. Saumya has created a tuple of countries she has already traveled to. Write a
# Python program to print each country using a for loop.
# countries
# traveled = ("Malaysia","Vietnam","Switzerland","Italy","Bhutan")

# traveled = ("Malaysia","Vietnam","Switzerland","Italy","Bhutan")
# i = 0
# for  item in range(i,5,1):
#       print(traveled[item])
   # Or

# traveled = ("Malaysia","Vietnam","Switzerland","Italy","Bhutan")
# for item in traveled:
#       print(item)

# Practice Set(Quick Recap)
# 1. Print numbers from 1 to 100 using a for loop.
# for number in range(1,101,1):
#       print(number)

# 2. Print numbers from 100 to 1 using a while loop.
# i = 1
# num = 100
# while(num>=i):
#       print(num)
#       num = num-1

# 3. Print all numbers between 1 and 50 except multiples of 5.
# n = 1
# num = 50
# while(n<=num):
#       if n%5!=0:
#             print(n)
#       n = n + 1
