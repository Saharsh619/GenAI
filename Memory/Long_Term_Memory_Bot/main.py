
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from memory import create_database, save_memory, get_memories

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

create_database()

chat_history = []

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    if user_input.startswith("/remember "):
        memory = user_input.replace("/remember ", "", 1)
        save_memory(memory)
        print("Memory saved!")
        continue

    if user_input == "/memories":
        memories = get_memories()

        print("\nSaved Memories:")

        for memory in memories:
            print("-", memory)

        continue

    memories = get_memories()

    memory_context = "\n".join(memories)

    system_prompt = f"""
    You are a helpful AI assistant.

    Here are the user's long-term memories:
    {memory_context}

    Use these memories to personalize your answers when relevant.
    """

    messages = [
        SystemMessage(content=system_prompt),
        *chat_history,
        HumanMessage(content=user_input)
    ]

    response = llm.invoke(messages)

    chat_history.append(HumanMessage(content=user_input))
    chat_history.append(AIMessage(content=response.content))

    print("AI:", response.content)
