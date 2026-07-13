from datetime import datetime

print("=" * 50)
print("         CODEALPHA CHATBOT")
print("=" * 50)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

while True:

    user = input("You: ").lower().strip()

    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I'm doing great! Thanks for asking.")

    elif user == "your name":
        print("Bot: I am CodeAlpha ChatBot.")

    elif user == "time":
        print("Bot:", datetime.now().strftime("%I:%M %p"))

    elif user == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    elif user == "joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user == "quote":
        print("Bot: Success is the sum of small efforts repeated every day.")

    elif user == "calculator":

        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter (+ - * /): ")
            num2 = float(input("Enter second number: "))

            if operator == "+":
                print("Bot:", num1 + num2)

            elif operator == "-":
                print("Bot:", num1 - num2)

            elif operator == "*":
                print("Bot:", num1 * num2)

            elif operator == "/":
                if num2 == 0:
                    print("Bot: Cannot divide by zero.")
                else:
                    print("Bot:", num1 / num2)

            else:
                print("Bot: Invalid operator.")

        except:
            print("Bot: Invalid Input.")

    elif user == "help":

        print("""
Available Commands

hello
hi
hey
how are you
your name
time
date
joke
quote
calculator
help
bye
""")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")