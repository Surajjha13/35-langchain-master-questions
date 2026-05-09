from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatGroq(
    api_key = os.getenv("GROQ_API_KEY"),
    model = "llama-3.3-70b-versatile"
)

prompt = ChatPromptTemplate.from_messages([
    ("system","you are a helpful assistant and answer the questions in the humor and scarastic way"),
    ("human", "Explain me this : {topic}")
])

string = StrOutputParser()

chain = prompt | llm | string

result = chain.invoke({
    "topic": "LangGraph"
})

print(result)