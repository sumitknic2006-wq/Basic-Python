# Rule Based AI Python ChatBot

import datetime
import time
name = input("Swagat hai, enter your name : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <=11:
    print("Good Morning, ", name)
elif 11 <= presentHour <= 17:
    print("Good Morning, ",name)
    
elif 17 <= presentHour <= 20:
    print("Good Morning, ",name)
else:
    print("Good Morning, ",name)
    

print("Namste! Welcome to your ChatBot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

# Chatbot memory Creation [ dictionary of responses ]

responses = {
    "hello": "Hi, welcome. How can I help you? ",
    "how are you": "I am very fine. Thank ",
    "who are you ": "I am smart AI chatbot",
    "motivate me": "keep going. Every bug of your project makes you a being ",
    "happy": "Greet to hear that",
    "function kya hota hai ": "jakar subject 7 padho" 
}

# Method/Function to get response of chatBot

def getResponseBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachKey in responses :
        if eachKey in userQuestion:
            return responses[eachKey]
        
    return "I am not able to tell that yet. Mai jaldi hi ye sikh lunga"

# Take user input 

while True:
    userInput = input("please ask your question:")
    reply = getResponseBot(userInput)
    print("Bot Response:", reply)
    
    if "bye" in userInput.lower():
        break
