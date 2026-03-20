# List in Python:-
#       store multiple values in single variable, square bracket And are mutable(change)
# Example:
# marks = [56,7,59,34,29,185]
# foods = ["samosa", "pizza" "burger"]
# students = ["Sumit kumar", 19, "patna"]

# Methods of Lists.
# Accesing elements(indexing):-
#        Each element in a list indexing starting from 0.
# food = ["chole bathure", "choco waffle", "gulag jamun", "roti", "apple"]
# print(len(food))
# print("first value of the list:",food[0])
# print("first value of the list:",food[3])

# Modifying Elements:-
#       Lists are changeable.
# food = ["chole bathure", "choco waffle", "gulag jamun", "roti", "apple"]
# food[0] = "GulabJamun" 
# print(food[0])
# print(food)

# String are immutable( no change )
# name = "sumit"
# name[1] = "o"
# print(name)

# List Slicing:-
#    you can extracts parts of a list usingslicing
# marks = [87,56,45,89,30]
# print(marks[1:4]) #56, 45, 89
# print(marks[ :3]) #87, 56, 45
# print(marks[-3:-1]) #45, 89

# Minmum and Maximum  
# marks = [87,56,45,89,30]
# print(max(marks))
# print(min(marks))

# marks = [87,56,45,89,30]
# marks.append(92) #last ke value hat jata hai jo value dete wo print hota hai.
# print(marks)

# marks.sort() #sort means assending order me value deta hai.
# print(marks)

# marks.pop(1) #pop means jo index dete hai pop me uska value hat jata hai.
# print(marks)

# marks.remove(89) #remove means jo value dete hai remove me wo hat jata hai.
# print(marks)

# marks.insert(1,56) #insert means jo index dege us index per value bapas a gya.
# print(marks)

# Q.take three food and store in list, print list and length
# food1 = input("Enter food1:")
# food2 = input("Enter food2:")
# food3 = input("Enter food3:")
# foodList = [food1,food2,food3]
# print(foodList)
# print(len(foodList))


#TUPLES

#Tuples in Python:-
#.     stores value like a list, but it is immutable(cnnot be changed after creation )
# Example:-
# myTuple = (87,64,33,95,76)
# studentTuple = ("Sumit","Khushi","manya")
# # studentTuple = "Anchal" #Tuple are immutable / Not changeable
# print(studentTuple[2])
# print(type(studentTuple))

#Empty Tuple
# emptyTuple = ()
# singleTuple = (1,)
# print(type(emptyTuple))
# print(type(singleTuple))

# studentTuple = ("Sumit","Khushi","manya","Sumit")
# print(studentTuple.index("Sumit"))
# print(studentTuple.count("Sumit"))
# print(studentTuple.count("Khushi"))

# Q. Create a tuple of your favorite 5 fruits.Then print
# i)The total number of fruits ii)The index of the selected fruit.
# fruitsTuple = ("Mango","Banana","Apple","Pineapple","Lichi")
# length = len(fruitsTuple)
# print(length)
# print(fruitsTuple)
# print(fruitsTuple[1])

# Q.Ask the user for their 3 favorite movies and store them in a list
# movies1 = input("Enter your movies1:")
# movies2 = input("Enter your movies2:")
# movies3 = input("Enter your movies3:")
# favoriteMovies = [movies1,movies2,movies3]
# print(favoriteMovies)

# Q.Create a tuple of marks(87,64,95,76) and print the heighest and lowest
# marks using max() and min().
# marks = (87,64,95,76)
# heighest = max(marks)
# lowest = min(marks)
# print("heighest=",heighest)
# print("lowest=",lowest)

# Q.Write a program to check grade based on marks (A/B/C/D) using if-elif-else.
# marks = int(input("Enter your marks:"))
# if(marks>=90):
#     print("your grade is A")
# elif(marks>=80):
#     print("your grade is B")
# elif(marks>=70):
#     print("your grade is C")
# else:
#     print("your grade is D")
     