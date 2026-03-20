# Class and Object:-
# Class: A blueprint/template
# Object: A real entity created from the class

# Example:-
# class Student:
#     name = "Saumya Singh" # attribute
# # creating object
# s1 = Student()
# print(s1.name)

# Class Creastion:-
# class Vehicle:
#     color = "black"  #attributes means classes ke ander jo variable bna rhe hai usi ko attribute kahte hai. 
#     petrolOrDiesel = "petrol" #attributes
#     maileage = "10" #attributes
    
# # Object Creation:-
# car = Vehicle()
# print(car.color)

# bike = Vehicle()
# print(bike.color)

# aeroplane = Vehicle()
# print(aeroplane.maileage)
# print(aeroplane.color)

# 1. Create a class Car with attribute brand = "Scorpio".
# class Car:
#     brand = "Scorpio"
# obj1 = Car()
# print(obj1.brand)

# 2. Create a class Laptop with attributes: brand, RAM, price. Create 2 objects
# with different values.
# class Laptop:
#     brand = "default"
#     RAM = "default 8Gb"
#     price = "default 1 Lacks"
# laptop1 = Laptop()
# laptop1.brand = "Macbook"
# laptop1.RAM = "16GB"
# print("Laptop1 Brand - ",laptop1.brand)

# laptop2 = Laptop()
# laptop2.brand = "Lenovo"
# print("Laptop2 Brand - ",laptop2.brand)

# The __init__() Constructor:-
# The __init__() function runs automatically whenever an object is created.
# It is used to initialize attributes.
# Example:-
# class Student:
#     def __init__(self, name):
#      self.name = name
# s1 = Student("Saumya Singh")
# print(s1.name)

# class Student:
#     schoolName = "ABC School"
#     def _init_(self):  # self ek object kah sakte hai iska matlab jo hum object banate hai usme init call hota hai. wo object yenha pass hota hai.
#         print("Whenever a new object is created automatically")
#         print(self)
# student1 = Student() # init method will be called
# print("Student1",student1)

# class Student:
#     schoolName = "ABC School"
#     def __init__(self, name, course):
#        self.name = name
#        self.course = course
# student1 = Student("Khushi", "Btech") # init method will be called
# print("Student1 name-",student1.name)
# print("Student1 course-",student1.course)

# student2 = Student("Ankit", "Bsc")
# print("student2 name-", student2.name)
# print("student2 course-", student2.course)

# Methods (Functions inside Class):-  class ke ander jo function hota hai use hum method.
# Methods define what an object can do.
# Example:-
# class Student:
#     def __init__(self, name):
#         self.name = name
#     def hello(self):
#         print("Hello",self.name)
# s1 = Student("Saumya")
# s1.hello()

# 1. Create class Student that takes 3 marks and has a method average().
# class Student:
# class Student:
#     def __int__(self, name, listOfMarks):
#         self.name = name
#         self.listOfMarks = listOfMarks
        
#     def average(self):
#         sum = 0
#         for eachValue in self.listOfMarks:
#             sum = sum+eachValue
#         average = sum/3
#         print("Average is: ",average)
        
# student1 = Student("Aditya", [90,98,99])
# student1.average()

# OOP Concepts – Abstraction & Encapsulation
# Abstraction:-
# Showing only essential details, hiding internal complexity.
# Example:-
# You use Instagram without knowing its backend code.
# In Python:-
# class Payment:
#     def pay(self):
#         print("Payment Successful")

# Encapsulation:-
# Wrapping data + methods inside a single unit (class).
# Data is protected using private variables.
# Example:-
# class Account:
#     def __init__(self, bal):
#         self.__balance = bal # private
#     def show_balance(self):
#         print("Balance:", self.__balance)

# Inheritance (Very Simple Explanation + Full Code):-
# Meaning:-
# When one class (child) gets the properties and methods of another class (parent).
# It avoids repeating code.
# Think:-
# Child class uses everything the parent class already has.
# Full Code:-

# Parent class
# class Vehicle:
#     def start(self):
#         print("Vehicle is starting")
# # Child class 1
# class Car(Vehicle):
#     def drive(self):
#         print("Car is now moving")
# # Child class 2
# class Bike(Vehicle):
#     def ride(self):
#         print("Bike is now riding")
# # Child class 3
# class Truck(Vehicle):
#     def load(self):
#         print("Truck is loading goods")
# # Using the classes
# c = Car()
# c.start() # from parent
# c.drive() # child specific
# b = Bike()
# b.start() # from parent
# b.ride() # child specific
# t = Truck()
# t.start() # from parent
# t.load() # child specific




        
    




        