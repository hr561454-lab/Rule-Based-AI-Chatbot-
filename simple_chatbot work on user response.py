
# LEFT side = what user types
# RIGHT side = what chatbot says back

responses = {
    "hello"         : "Hi there! How can I help you?",
    "hi"            : "Hello! Nice to meet you!",
    "how are you"   : "I am doing great! How about you?",
    "what is ai"    : "AI means teaching machines to think like humans!",
    "what is python": "Python is a programming language used to build AI!",
    "joke"          : "Why did the programmer quit? Because he didn't get arrays! ",
    "your name"     : "My name is DecoBot, your AI assistant!",
    "bye"           : "Goodbye! See you later! "
}

# Program starts here
print("=====================================")
print("     Welcome to DecoBot Chatbot!     ")
print("  Type 'bye' to exit the chatbot     ")
print("=====================================")
print()

# LOOP - keeps the chatbot running until user types 'bye'
while True:

    # Step 1 - Take input from user
    user = input("You: ")

    # Step 2 - Make it lowercase so HELLO and hello are treated same
    user = user.lower().strip()

    # Step 3 - If user types 'bye', stop the chatbot
    if user == "bye":
        print("Bot: Goodbye! See you later! ")
        break

    # Step 4 - Search for answer in dictionary
    # If found   => print that answer
    # If not found => print default message
    if user in responses:
        print("Bot:", responses[user])
    else:
        print("Bot: Sorry, I did not understand. Please try again!")

    print()  # Empty line for spacing
