def get_reply(message):
    """Return a reply based on the user's message."""
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hi! How can I help you?"
    elif message in ["how are you", "how are you?"]:
        return "I'm fine, thanks! How are you?"
    elif message in ["what is your name", "what is your name?"]:
        return "I'm a simple Python chatbot."
    elif message in ["what can you do", "what can you do?"]:
        return "I can reply to a few simple messages."
    elif message in ["bye", "goodbye", "exit", "quit"]:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that message yet."


def main():
    print("================================")
    print("       SIMPLE PYTHON CHATBOT")
    print("================================")
    print("Type 'bye' whenever you want to end the chat.\n")

    while True:
        user_message = input("You: ")
        reply = get_reply(user_message)
        print("Bot:", reply)

        if user_message.lower().strip() in ["bye", "goodbye", "exit", "quit"]:
            break


if __name__ == "__main__":
    main()
