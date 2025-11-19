# week3_chatbot.py
# Week-3 Task: Interactive Chatbot using OpenAI API

import openai

# -----------------------------------------
# INSERT YOUR OPENAI API KEY BELOW
# -----------------------------------------
openai.api_key = "YOUR_OPENAI_API_KEY_HERE"


def chatbot():
    print("🤖 Week-3 Interactive Chatbot")
    print("Type 'exit' to quit the chat.\n")

    conversation_history = []

    while True:
        user_message = input("You: ")

        if user_message.lower() == "exit":
            print("Bot: Goodbye! 👋")
            break

        conversation_history.append({"role": "user", "content": user_message})

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=conversation_history
            )

            bot_reply = response["choices"][0]["message"]["content"]
            print("Bot:", bot_reply)

            conversation_history.append(
                {"role": "assistant", "content": bot_reply}
            )

        except Exception as error:
            print("Error:", error)
            break


if __name__ == "__main__":
    chatbot()
