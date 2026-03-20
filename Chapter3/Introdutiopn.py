# 1. Creating String:- create string in different ways  
# str1 = 'Hello'
# str2 = "Sumit"
# str3 = '''Python course'''
# print(str1)
# print(str2)
# print(str3)

# String concatination.
# str1 = 'Hello'
# str2 = "Sumit"
# print(str1 + " " + str2)

# Length of String.
# str1 ='Hello'
# str2 = 'Sumit Kumar'
# print(len(str1))
# print(len(str2))

# 2. Indexing:-
#      Each character in string has a position(index) starting from 0.
# str1 = "Sumit"
# length = len(str1)
# print(length) #5
# print(str1[0]) #S
# print(str1[4]) #t
# str1[0] = 'm' #string are immutable( no change )

# 3.Slicing:-
#        slicing lets up access of part of a string
# str = 'GulabJamun' #str[start : end] # end index is excluded
# firstHalf = str[0:5] #Gulab
# trialFirsthalf = str[ :5] #Gulab
# print(firstHalf) 
# print(trialFirsthalf) 

# secondHalf = str[5:10] #Jamun
# trialSecondhalf = str[5: ] #Jamun
# print(secondHalf) 
# print(trialSecondhalf) 

# Negative indexing
# str = "GulabJamun"
# print(str[-5:-1])

# Q.write a program that takes your favorite food name as input and prints:
# The middle 3 characters
# The last two characters
# str = input("enter the value: ")
# mid = len(str)//2
# output = str[mid-1:mid+1]
# output1 = str[-2]
# print(output)
# print(output1)

# str = "Green"
# middle3ch = str[1:4] #een
# last2ch = str[3:5] #en
# print(middle3ch)
# print(last2ch)

# 4. Common String Methods
# str = "Sumit kumar"
# print(str.upper()) #All character are capital
# print(str.lower()) #All charater are small
# print(str.title()) #first character is capital
# print(str.find("n")) #kitne index per hai
# print(str.replace("singh", "Best")) #koi string one to another me replace
# print(str.count("i")) #count the occurance

# 5.Formaterd string(f-Strings):-
#          f-string make it easy to include variable inside the string.
# name = "Sumit Kumar"
# age = 19
# print(f"My name is {name} and I am {age} years old.") 

# 6.Escape Sequence
# print("Hello World")
# print("Hello\nWorld")
# print("Hello\tWorld" )

# 7.Mini Project: Emoji Converter :-
#        convert text-based emotions into emojis
# msg = input("Enter your message: ")
# msg = msg.replace("s","smile")
# msg = msg.replace("n","normal")
# print(msg)

# 8.Extra string operation
# repetation:
# str = "Yum!"*3
# print(str)

#Membership:
# str = "a" in "banana"
# str1 = "z" not in "mango"
# print(str)
# print(str1)

# Q.Write a program that. i)takes a sentence as input
#  ii)converts it to lowercase  iii)Replace all spaces " "with underscores
# iv)print new string
# str = "Apple"
# str1 = str.lower()
# str2 = str.replace("Apple","Mango")
# print(str1)
# print(str2)

# Q.Write a program that takes a sentence and prints:
# i)Total character (len()) ii)Uppercase version iii)Lowercase version
# str = "Sage University"
# print(len(str)) #15
# print(str.lower()) #sage university
# print(str.upper()) #SAGE UNIVERSITY

# Q.Write a python program that takes any word or sentence as input and prints:
# i)The first character ii)The last character iii)The total number of characters
# str = input("Enter of the sentence or word of program: ")
# print("First character = ",str[0])
# print("Last character = ",str[4])
# print("Total number of character ",str[0:5])

