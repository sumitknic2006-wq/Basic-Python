# 2. Function Definition and Calling:-
# We use the keyword def to define a function, and call it by writing its name
# followed by parentheses ().

# Syntax:-
# def function_name():
# code block

# Example:-
# def welcome():
# print("Welcome to Python, Saumya!")
# welcome()

# 1. Write a function display_python() that prints "Python is Fun!".
# def display_python():
#     print("Python is Fun!")
# display_python()

# 2. Create a function learn() that prints three Python topics.
# def learn():
#     print(" For Loop\n","While Loop\n","Slicing")
# learn()

# 3.Simle function with a no agruments and Explain what happens if you call a function before defining it.
# def IamBest():
#     print("Just a Trial Function")
# IamBest()

# 3. Function Parameters & Arguments:-
# Functions can accept parameters , data passed from outside.
# The values given when calling the function are arguments.

# Example:-
# def greet(name):
# print("Hello",name)

# greet("Saumya Singh")
# def add(a, b):
# print("Sum = ", a + b)
# add(5, 10)

# Function Definition With Parameters:-
# def average(a, b):
#     averageValue = (a+b)/2
#     print(averageValue)
# # Function calling with Arguments
# average(5, 10)
# average(15, 10)
# average(55, 10)

# Practice Question:-
# 1. Write a function show_age(name, age) that prints: "Saumya Singh is 21
# years old".
# def show_age(name,age):
#     print(" Saumya Singh is 21 years old ")
# show_age("name","age")

# 2. Create a function add_numbers(a, b) that prints both the sum and
#difference.
# def add_number(a,b):
#     sum = a+b
#     difference = a-b
#     print(sum)
#     print(difference)
# add_number(5,8)

# 3. Write a function fav_food(food) that prints "Saumya loves <food>".
# def fav_food(food):
#     print("Saumya loves <food>" )
# fav_food("Panner")

## 4. Default & Keyword Arguments:-
# Default Arguments:-
# If no argument is provided, a default value is used.

# def greet(name="Saumya"):
#     print("Hello",name)
# greet()
# greet("Riya")

# Keyword Arguments:-
# We can use the parameter name while passing values.
# def student_info(name,age):
#     print(name, "is", age, "year old.")
# student_info(age = 21, name="Saumya Singh") # keyword argument use kahte hai jisme humfunction call karte time prameter ka nam value likhte hai.

# Practice Questions
# 1. Define a function message(text= "Keep Learning!") and call it with and without an argument.
# def message(text):
#     print(" Keep Learning ")
# message(text = "Keep Learning")

# 2.Create a function login(username, password="1234") that prints the credentials.
# def login(username, password = "1234"):
#     print("roysumitpatel@gmail.com\n","1234")
# login(username="roysumitpatel@gmail.com", password = "1234")

# def average(a, b):
#     averageValue = (a+b)/2
#     print(averageValue)
# # Function calling with Arguments
# average(5, 10)
# average(15, 10)
# average(55, 10)

# 1. Write a function show_age(name, age) that prints: "Saumya Singh is 21 years old."
# def show_age(name,age):
#     print("Saumya singh is 21 years old")
# show_age("name", "age")
#    or

# def show_age(name = "Saumya Singh",age = 25):
#     print(f"{name} is {age} year old")
# show_age("Saumya singh", 25)
# show_age()
# show_age("Divya", 19)



# 4 Return Statement:-
# The return statement is used to send a value back from a function.
# After return, the function stops execution.

# Example:-
# def add(a, b):
# return a + b
# result = add(10, 20)
# print("Result =" , result)

# def multiply(a = 10,b = 10):
#     return a*b
# result = multiply(5,10)
# print(result)
# print(multiply(10,10))

# 1. Write a function square(num) that returns the square of a number.
# def square(num= 10):
#     return num**2
# print(square(3))

# 2. Write a function that takes a string and returns the count of vowels and
#consonants separately.
# def countVowConso(userInput):
#     #define vowels
#     vowels = "aeiouAEIOU"
#     countVowel = 0
#     countConsonants = 0
    
#     #SAUMYA123
#     for eachCharacter in userInput:
#         if(eachCharacter.isalpha()):
#             if(eachCharacter in vowels):
#                 countVowel = countVowel + 1
#             else:
#                 countConsonants += 1
#     return countVowel , countConsonants

# # Function call
# vowels,consonants = countVowConso("Saumya Singh")
# print(vowels,consonants)       

# 3. Define a function convert_to_upper(word) that returns the uppercase
# version of the string.
# def convert_to_upper(word):
#     return word.upper()
# print(convert_to_upper("Sumit Kumar"))

# 4. Create a function full_name(fname, lname) that returns the full name
# joined with a space.
# def full_name(fname,lname):
#     return fname+lname
# print("sumitKumar")

# 6 Variable Scope (Local vs Global):-
# ● Local Variable: Defined inside a function — accessible only within it.
# ● Global Variable: Defined outside any function — accessible everywhere.

# Example:-
# x = 10 # global variable
# def show():
#     x = 5 # local variable
#     print("Inside function:", x)
# show()
# print("Outside function:", x)

# 7 None in Python:-
# None means no value.
# If a function does not return anything, it automatically returns None.

# Example:-
# def greet():
#     print("Hello Saumya!")
# result = greet()
# print(result)
# # Output:
# # Hello Saumya!
# # None

# 8 Recursive Functions:-
# A recursive function is one that calls itself.
# It must have a base case (stopping condition) and a recursive case (repeats
# the function).

# Example (Factorial):-
# def factorial(n):
#   if n == 1:
#     return 1
#   return n * factorial(n - 1)
# print(factorial(5))

# Example (Fibonacci):-
# def fibonacci(n):
#   if n <= 1:
#     return n
#   return fibonacci(n-1) + fibonacci(n-2)
# for i in range(6):
#   print(fibonacci(i), end=" ")

# Practice Question.
# 1. Ek function banao jo kisi number ka square print kare.
# def square(n):
#     print(n*n)
# square(4)

# 2. Ek function likho jo do numbers ka addition kare.
# def add(a,b):
#     print(a+b)
# add(5,8)

# 3. Ek function banao jo user ka naam lekar “Hello” print kare.
# def user(name):
#     print(name)
# user("Hello")

# 4. Ek function likho jo check kare number even hai ya odd.
# def EvenOdd(num):
#     if(num%2 == 0):
#         print("Even")
#     else:
#         print("odd")
# EvenOdd(34)

# 5. Ek function banao jo 1 se N tak ke numbers print kare.
# def OneToN(n):
#     for item in range(1,n+1):
#         print(item)
# OneToN(5)

# 6. Ek function likho jo do numbers ka sum return kare.
# def sum(a,b):
#     return a+b
# result = sum(4,2)
# print("result:",result)

# 7. Ek function banao jo kisi number ka cube return kare.
# def cube(a):
#     return a**3
# print(cube(4))

# 8. Ek function likho jo maximum of two numbers return kare.
# def max(a,b):
#     if(a>b):
#         return a
#     else:
#         return b
# print(max(34,12))

# 9. Ek function banao jo area of circle return kare.
# def area(r):
#     return 3.14*(r**2)
# print(area(4))

# 10. Ek function likho jo kisi list ka average nikale.
# def avg_list(numbers):
#     total = 0
#     for i in numbers:
#         total = total+i
#         avg = total/len(numbers)
#         return avg
#     # call by function
# my_list = [20,34,45,29]
# print(avg_list(my_list))

# Return ka concept:-
# def add(a,b):
#     print("sum")
#     return a+b  # return ke bad jo bhi line likhte hai wo khatm ho jata hai.
#     print("Thanks")
# result = add(2,3)
# print(result)

#    or
# def add(a,b):
#     print("Sum")
#     return a+b
#     print("Thanks")
# print(add(2,3))

# or
# def add(a,b):
#     print("Sum") # function perform
#     return a+b # return means value dena
#     print("Thanks")
# add(2,3)
# print("* * * * * * *")
# result = add(2,3)
# print(result)