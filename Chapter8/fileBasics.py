# Opening Files:-
# Python uses the open() function:
# file = open("filename","mode")

# Example:-
# file = open("mast.txt","r")
# data = file.read()  # file ke ander jo data hai use hum data nam ke variable me store ker diye hai.
# print(" data of the file is: ", data)

# 2. Write a program to read a text from a given file certificate.txt and find
# whether it contains the word live.
# file = open("certificate.txt","r")
# dataOfFile = file.read()
# dataOfFile = dataOfFile.lower()

# if "live" in dataOfFile:
#     print("Yes Live word is present in the file ") 
# else:
#     print("No")

# 4. Open a file called report.txt in write mode.
# file = open("report.txt","w") #write
# file.write("Kafi sahi se python sikh rahe hai. Mast")

# 1. Write your name and class into a file named intro.txt.
# file = open("intro.txt","w")
# file.write("Sumit Kumar \nB.Tech")

# append
# file = open("report.txt","a")
# file.write(" Mai to majak ker rahi thi")

# Create a New File:-
# file = open("report12345.txt","x")
# file.write("Mai to majak ker rahi thi")

