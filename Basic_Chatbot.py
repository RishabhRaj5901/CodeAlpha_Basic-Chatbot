

# Goal: Build a simple rule-based chatbot
# Scope:
#   :-Input from user like: "hello","how are you","bye".
#   :-Predefined replies like: "Hi", "I'am fine, thanks!","Goodbye!".

# Key Concepts used: if-else, functions, loops, inuput/output.

print("\t\t*********Welcome to Chatbot*********\t\t\n")

# Predefined function which take action.
def bot_response(user_input):
    
    if "hello" in user_input or "hi" in user_input:
        return "Bot: Hi! there how may i help you?"
    
    elif "how are you" in user_input:
        return "Bot: I'm fine, thanks!"

    elif "bye" in user_input:
        return "Bot: Good Bye"
    
    else:
        return "Sorry i am not able to understand, I am under training. You may start form hello or hii"



print("Enter Bye to close conversation")

while True:
    user_input=input("You: ").lower()
    
    bot_reply=bot_response(user_input)
    print(bot_reply)

    if(user_input == "bye"):
        break;




