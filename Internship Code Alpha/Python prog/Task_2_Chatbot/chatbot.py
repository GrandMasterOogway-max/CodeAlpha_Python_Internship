def get_reply(user_input):
    """Return a predefined reply based on the user's message."""
    message = user_input.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi!"
    elif message == "how are you":
        return "I'm fine, thanks!"
    elif message == "what is your name":
        return "I'm a simple chatbot."
    elif message == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."


def chatbot():
    print("=== SIMPLE CHATBOT ===")
    print("Type 'hello', 'how are you', or 'bye'.\n")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print("Bot:", reply)

        if user_input.lower().strip() == "bye":
            break


chatbot()