
from langchain_ollama import ChatOllama
from book_tool import search_google_books

llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.3
)
tools = [search_google_books]

llm_with_tools = llm.bind_tools(tools)



def ask_llm(question: str):
    messages = [
        ("system", "You are an AI Book Assistant. "
                   "Use the Google Books search tool when the user asks "
                   "to find or recommend books. "
                   "Recommend books based on the retrieved results. "
                   "Do not invent book details."),
        ("human", question)
    ]

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        messages.append(response)

        for tool_call in response.tool_calls:
            if tool_call["name"] == "search_google_books":
                tool_result = search_google_books.invoke(
                    tool_call["args"]
                )

                messages.append(
                    {
                        "role": "tool",
                        "content": str(tool_result),
                        "tool_call_id": tool_call["id"]
                    }
                )

        final_response = llm.invoke(messages)
        return final_response.content

    return response.content
if __name__ == "__main__":
    topic = input("Enter a book topic: ")

    answer = ask_llm(
        f"Recommend 3 books about {topic} using Google Books search."
    )

    print("\nAI Book Assistant:")
    print(answer)