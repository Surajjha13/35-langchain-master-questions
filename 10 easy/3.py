from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key = os.getenv("GROQ_API_KEY"),
    model = "llama-3.3-70b-versatile"
)

prompt1 = ChatPromptTemplate.from_messages([
    ("system", "you are a professioanl writer who write best selling stories"),
    ("human", "write a story about: {topic}")
])

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "you are a professional story title make your task is to decide decide the story title based on given story"),
    ("human", "decide the story title based on this story: {story}")
])

parser = StrOutputParser()

chain1 = prompt1 | llm | parser
chain2 = prompt2 | llm | parser

sequence_chain = {"story":chain1} | chain2

result = sequence_chain.invoke({
    "topic": "The graveyard of a solo heart"
})

print(result)
