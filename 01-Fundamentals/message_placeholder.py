import json
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

with open("01-Langchain/chat_history.json", "r") as f:
    history_data = json.load(f)

chat_history = []

for msg in history_data:
    if msg["role"] == "human":
        chat_history.append(HumanMessage(content=msg["content"]))

    elif msg["role"] == "ai":
        chat_history.append(AIMessage(content=msg["content"]))


chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

prompt = chat_template.invoke({
    "chat_history": chat_history,
    "query": "Where is my refund?"
})

print(prompt)