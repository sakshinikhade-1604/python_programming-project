# simple rule-based chatbot in Python

def simple_chatbot():
    print("Chatbot: Hello! I am a simple chatbot. (type 'quit' to exit)")

    while True:
        user_input = input("You: ").strip().lower()

        if user_input == "quit":
            print("Chatbot: Goodbye! 👋")
            break

        if any(greet in user_input for greet in ["hello", "hi", "hey"]):
            print("Chatbot: Hello there! How can I help you today?")
        elif "how are you" in user_input:
            print("Chatbot: I'm just a program, but I'm doing fine. How about you?")
        elif "name" in user_input:
            print("Chatbot: I’m a friendly chatbot built in Python.")
        elif "help" in user_input:
            print("Chatbot: I can answer simple questions. Try greeting me or asking how I am.")
        elif any(word in user_input for word in ["bye", "goodbye", "see you"]):
            print("Chatbot: Goodbye! Have a nice day.")
            break
        else:
            print("Chatbot: Sorry, I don't understand that. Can you ask something else?")

if __name__ == "__main__":
    simple_chatbot()
 