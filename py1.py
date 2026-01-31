print("\n====i am your ai assistant====\n")
print("please type your problem\n")
print("Career Guidance")
print("Mental Health Support")
print("Academic Help")
print("break to exit")
while True:
    choice = input("Enter the number corresponding to your choice: ")
    if "career" in choice.lower().strip():
        print("Assistant : I can help you with career guidance. What field are you interested in?")
    elif "mental" in choice.lower().strip():
        print("Assistant : I can provide support for mental health. How are you feeling today?")
    elif "break" in choice.lower().strip():
        print("Assistant : Exiting the program. Take care!")
        break
    elif "academic" in choice.lower().strip():
        print("Assistant : I can assist you with academic help. What subject do you need help with?")
    else:
        print("Assistant : I'm sorry, I didn't understand your choice.")
        

 