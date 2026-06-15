def chatbot():
    print("🤖 CodeAlpha Chatbot")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user_input == "what is your name":
            print("Bot: I am a simple Python Chatbot.")

        elif user_input == "who created you":
            print("Bot: I was created as a CodeAlpha internship project.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Run chatbot
chatbot()
