from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key = os.getenv("GROQ_API_KEY"),
    model = "llama-3.3-70b-versatile"
)

parser = StrOutputParser()

prompt = ChatPromptTemplate.from_messages([
    ("system", "you are a helpful assistant"),
    MessagesPlaceholder(variable_name = "chat_history"),
    ("human", "{input}")
])

chain = prompt | llm | parser

chat_history = []

def chatwithgroq(user_input):
    response = chain.invoke({
        "input": user_input,
        "chat_history":chat_history
    })
    chat_history.append((HumanMessage(content=user_input)))
    chat_history.append((AIMessage(content=response)))

    return response

print(chatwithgroq("hi my name is suraj"))
print(chatwithgroq("i am learning langchain"))
print(chatwithgroq("what is my name and what am i learning?")) 

