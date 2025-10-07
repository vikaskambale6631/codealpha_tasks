# --- Simple Rule-Based Chatbot ---

def chatbot_response(user_input):
    user_input = user_input.lower()  # make input case-insensitive

    if user_input in ["hi", "hello", "hey"]:
        return "Hi there! 👋"
    elif user_input in ["how are you", "how are you doing"]:
        return "I'm just a program, but I'm doing great! 😄"
    elif user_input in ["bye", "goodbye", "see you"]:
        return "Goodbye! Have a great day! 👋"
    elif user_input in ["what's your name", "who are you"]:
        return "I'm your friendly chatbot! 🤖"
    else:
        return "I'm not sure how to respond to that 🤔"

# Main conversation loop
print("=== Simple Chatbot ===")
print("Type 'bye' to end the chat.\n")

while True:
    user_message = input("You: ")
    response = chatbot_response(user_message)
    print("Bot:", response)

    if user_message.lower() in ["bye", "goodbye", "see you"]:
        break
