from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key = os.getenv("GROQ_API_KEY"),
    model = "llama-3.3-70b-versatile"
)

prompt1 = ChatPromptTemplate.from_messages([
    ("system", "you are a professional teacher"),
    ("human", "explain: {topic}")
])

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "you are a professional software engineer"),   
    ("human", "explain: {topic}")
])

parser = StrOutputParser()

chain1 = prompt1 | llm | parser
chain2 = prompt2 | llm | parser

parallel_chain = RunnableParallel({
    "teacher_explained": chain1,
    "engineer_explained": chain2
})

result = parallel_chain.invoke({
    "topic": "the concept of recursion"
})
print("Teacher's explanation:")
print(result["teacher_explained"])
print("\nEngineer's explanation:")
print(result["engineer_explained"])