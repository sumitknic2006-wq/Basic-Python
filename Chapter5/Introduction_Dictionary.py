# Dictionary in python:-
#.      used to store data in key-value pairs,unordered and changebale.
# Example:-
# student = {
#     "name": "Sumit Kumar",
#     "age": 19,
#     "city": "Nawada"
# }
# "name","age","city" is keys and "Sumit kumar",19,"Nawada" is values

# Accessing, adding or updating Values
# student = {
#     "name": "Sumit Kumar",
#     "age": 19,
#     "city": "Nawada",
#     "rollNumber": 1150,
#     "name": "Khushi", 
#     "name": "Anchal Mourya" # Jab do or more key same aata hai to jo sabse last aayega uska value print hota ha 
# }
# print(type(student))
# print(student["name"])
# print(student["city"])
# print(student)

# student["city"]= "Hyderabad" # Agar key same hota hai to usme value ko update ker deta hai. #updating
# print(student)

# student["favSubject"]= "Maths" # Adding values
# print(student)

# student.pop("favSubject") # Removing values
# print(student)

# print(student.key()) # .key() means Return all key

# print(student.values()) # .values means return all values

# print(student.items()) # .items means return all key-values pair as tuples

# print(student.get("name")) # .get(key) means return value of key safely

# print(student.update({"city":"Patna"})) # .update(new_dict) means update dictionary with another

# Q.Create a dictionary named marks to store marks of 3 subject.
# Add the subject one by one and prints the final dictionary
# marks = {}
# # print(type(marks)) 
# marks["Maths"] = 81
# marks["Chemistery"] = 75
# marks["Computer science"] = 90
# print(marks)
 
# SETS

# Sets in Python:-
#.       A set is collection of unordered and unique items. Sets 
# automatically remove duplicate elements and are written using curly braces {}. 
# Example:-
# language = {"python","c++","java","python"}
# print(language) # "c++","java","python"

# food = {"panner","chole bathure","sandwitch","golegappe","panner"} # non empty set hai.
# print(type(food))
# print(food) # sets do not entertain duplicay
# food.add("kunafa")
# print(food)
# food.remove("chole bathure") # .remove(e1) means remove  element(e)
# print(food)
# food.pop() # .pop() means removes a random element
# print(food)
# food.union({"panner","gulabjamun"}) #combines both sets  
# print(food)
# food.intersection({"panner","golegape"}) #common element of both sets.

# emptySet = set()
# print(type(emptySet))  #empty set hai.

# Q.you are given a list of programming language:
#["Python","Java","C++","Python","Java","C"]
#convert it into a set and print how many unique language Divya knows
# programmingList = ["Python","Java","C++","Python","Java","C"]
# print(type(programmingList))
# programmingSet = set(programmingList)
# print(type(programmingSet))
# print("Divya knowns many language",len(programmingSet))

# Q.Create a dictionary storing meaning of 3 english words.
# englishWords = {
#     "words1": "Reliable",
#     "words2": "Lie",
#     "words3": "Debate"  
# }
# print(type(englishWords))
# print(englishWords["words1"])
# print(englishWords["words2"])
# print(englishWords["words3"])

# Q.Create a set of numbers and show union and interaction with another set.
# food = {"gulabjamun", "pasta", "panner", "pasta"}
# # food.union({"pasta","fish"})
# food.intersection({"pasta","fish"})

# Q.Try to add both integer 9 and float 9.0 to a set and observe what happens.
# a = { "9" }
# a.add("9.0")
# print(a)



