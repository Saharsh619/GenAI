
import ollama

print("Gemma Chatbot Started!")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    print("Gemma: ", end="", flush=True)

    stream = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "user", "content": user_input}
        ],
        stream=True,
        options={
            "temperature": 0.7,
            "top_p": 0.9,
            "top_k": 40,
            "num_predict": 500,
            "repeat_penalty": 1.1,
            "seed": 42
        }
    )

    for chunk in stream:
        print(chunk["message"]["content"], end="", flush=True)

    print("\n")
