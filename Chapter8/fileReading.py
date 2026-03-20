# Reading Files:-
# a) Read enter file:-
# file = open("report.txt", "r")
# data = file.read()
# file.close()

# with open("report.txt", "r") as f:
#     data = f.read()
#     print("File Data", data)

# Read line by line :- one by one line ko padta hai jab last line per aa jaiyega uske bad line empty data hi dega. 
# with open("newTextFile.txt","r") as f:
    # line1 = f.readline()
    # line2 = f.readline()
    # line3 = f.readline()
    # line4 = f.readline()
    # line5 = f.readline()
    # line6 = f.readline()
    # data = f.read()
    # print("line1",line1)
    # print("line2",line2)
    # print("line3",line3)
    # print("line4",line4)
    # print("line5",line5)
    # print("line6",line6)
    # print("File Data", data)
    
#c) Read all lines
# with open("notes.txt", "r") as f:
#     lines = f.readline()
#     print(lines)
       
# with open("newTextFile.txt","r") as f:
#     readLinesMethod = f.readlines()
#     print(readLinesMethod)

# 2. Read only the first line of bio.txt.
# with open("bio.txt","r") as f:
#     line1 = f.readline
#     print("line 1", line1)

# 3. Print how many lines are present in notes.txt.
# import os
# with open("notes.txt", "r") as f :
#     listOfLines = f.readlines()
#     print("output of readlines Function", listOfLines)
#     print("Number of Line in File", len(listOfLines))
    
# Renaming The File:-
# os.rename("report.txt", "Khushi.txt")
# os.remove( "Khushi.txt")
    
    