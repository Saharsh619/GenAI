
from typing import TypedDict
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command


llm = ChatOllama(
    model="qwen2.5s:3b",
    temperature=0.7
)


class ChatState(TypedDict):
    question: str
    answer: str
    approved: bool


def generate_answer(state: ChatState):
    response = llm.invoke(
        f"""
        Answer the following question clearly and concisely.

        Question: {state['question']}
        """
    )

    return {"answer": response.content}


def human_approval(state: ChatState):
    decision = interrupt(
        {
            "question": state["question"],
            "answer": state["answer"],
            "message": "Do you approve this answer?"
        }
    )

    return {"approved": decision}


def revise_answer(state: ChatState):
    response = llm.invoke(
        f"""
        The human rejected your previous answer.

        Question: {state['question']}

        Previous Answer: {state['answer']}

        Generate a better and improved answer.
        """
    )

    return {"answer": response.content}


def check_approval(state: ChatState):
    if state["approved"]:
        return "finalize"
    else:
        return "revise"


def finalize(state: ChatState):
    print("\nAnswer approved by human!")
    print("Final Answer:", state["answer"])

    return {}


builder = StateGraph(ChatState)

builder.add_node("generate_answer", generate_answer)
builder.add_node("human_approval", human_approval)
builder.add_node("revise_answer", revise_answer)
builder.add_node("finalize", finalize)

builder.add_edge(START, "generate_answer")
builder.add_edge("generate_answer", "human_approval")

builder.add_conditional_edges(
    "human_approval",
    check_approval,
    {
        "finalize": "finalize",
        "revise": "revise_answer"
    }
)

builder.add_edge("revise_answer", "human_approval")
builder.add_edge("finalize", END)

memory = MemorySaver()

app = builder.compile(checkpointer=memory)


question = input("\nEnter your question: ")

config = {
    "configurable": {
        "thread_id": "hitl_chat_1"
    }
}

initial_state = {
    "question": question,
    "answer": "",
    "approved": False
}

result = app.invoke(initial_state, config=config)

while True:

    if "__interrupt__" in result:
        approval_data = result["__interrupt__"][0].value

        print("\nGenerated Answer:")
        print(approval_data["answer"])

        decision = input(
            "\nDo you approve this answer? (yes/no): "
        ).strip().lower()

        if decision == "yes":
            result = app.invoke(
                Command(resume=True),
                config=config
            )

        elif decision == "no":
            result = app.invoke(
                Command(resume=False),
                config=config
            )

        else:
            print("Please enter yes or no.")
            continue

    else:
        break

