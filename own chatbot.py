from ollama import chat

print("Mistral Chatbot (type 'exit' to quit)")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bye 👋")
        break

    response = chat(
        model="mistral",
        messages=[{"role": "user", "content": user_input}]
    )

    print("Bot:", response["message"]["content"])
