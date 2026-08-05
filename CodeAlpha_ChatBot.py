
import datetime
import random

def chatbot():
    print("=" * 45)
    print("  🤖 WELCOME TO CODEALPHA SMART CHATBOT 🤖")
    print("  Type 'help' to see commands | 'bye' to exit")
    print("=" * 45)

    jokes = [
        "Why do Python programmers wear glasses? Because they can't C!",
        "Teacher: Beta agar 2+2=4 hota hai to 2+2+2 kitna hoga? Student: Sir 2-2-2 😂",
        "Doctor: Roz 1 apple khao. Patient: Doctor sahab, sasta wala batao 😅",
        "Mummy: 10 baje so jao. Me at 2 AM: Bas 5 min aur reel dekh lu 📱",
        "Exam me 3 sawal aaye. 1 aata tha, 2nd bhool gaya, 3rd samajh hi nahi aaya. Result: Pass with Tension!"
    ]

    while True:
        user_input = input("\nYou: ").lower().strip()

        # 1. Greeting
        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hello! How are you doing today?")

        # 2. How are you
        elif user_input == "how are you":
            print("Bot: I'm doing great! Thanks for asking. What about you?")

        # 3. Name
        elif "your name" in user_input:
            print("Bot: I'm CodeAlpha Bot v1.0. You can call me Alpha!")

        # 4. Date and Time
        elif "time" in user_input:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Bot: Current time is {current_time}")

        elif "date" in user_input or "today" in user_input:
            current_date = datetime.datetime.now().strftime("%d-%m-%Y")
            print(f"Bot: Today's date is {current_date}")

        # 5. Joke
        elif "joke" in user_input or "funny" in user_input:
            print("Bot:", random.choice(jokes))

        # 6. Help
        elif user_input == "help":
            print("Bot: I can respond to: hello, how are you, time, date, joke, "
                  "weather, purpose, thank you, bye")

        # 7. Weather
        elif "weather" in user_input:
            print("Bot: I can't check real weather, but I hope it's sunny where you are! ☀️")

        # 8. Purpose
        elif "purpose" in user_input or "what can you do" in user_input:
            print("Bot: I can chat, tell jokes, tell time/date, and help you!")

        # 9. Thank you
        elif "thank" in user_input:
            print("Bot: You're most welcome! Glad I could help 😊")

        # 10. Good
        elif "good" in user_input or "fine" in user_input:
            print("Bot: That's great to hear!")

        # 11. Exit
        elif user_input == "bye" or user_input == "exit":
            print("Bot: Goodbye! Have an amazing day. Come back soon!")
            break

        # 12. Default
        else:
            print("Bot: Sorry, I didn't get that. Type 'help' to see what I can do.")

# Run the chatbot
if __name__ == "__main__":
    chatbot()