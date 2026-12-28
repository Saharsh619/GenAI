
from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama

from tools import tools


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)

agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt="You are a helpful AI agent. Use tools when needed to answer the user's questions accurately."
)


print("AI Agent Chatbot Started!")
print("Type 'exit' to stop.\n")


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        }
    )

    print("\nAI:", response["messages"][-1].content)
    print()
