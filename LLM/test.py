
import ollama

print("Gemma Chatbot Started!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    response = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("Gemma:", response["message"]["content"])
