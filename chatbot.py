
def chatbot():
    print("Chatbot: Hi! Welcome!")
    print("Chatbot: Type 'bye' to exit.")

    while True:
        user = input("You: ").lower().strip()

        if user in ["hello", "hi"]:
            print("Chatbot: Hello! How can I help you?")

        elif user == "how are you":
            print("Chatbot: I'm fine, thank you!")

        elif user == "what is your name":
            print("Chatbot: I am a Python chatbot.")

        elif user == "thank you":
            print("Chatbot: You're welcome!")

        elif user == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")

chatbot()
