def chatbot():
    while True:
        user_input = input("You: ").lower() 
        if user_input in ["hello","hi"]: 
            print("Chatbot: Hi!")
        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")
        elif user_input in ["bye", "goodbye"]:
            print("Chatbot: Goodbye!")
            break
        else:
            print("Sorry, I don't understand that.")
chatbot()