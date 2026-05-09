# 35 LangChain Master Questions

Learn LangChain by building 35 practical projects, moving from beginner-friendly chains to advanced agentic workflows.

This repository is designed as a hands-on learning path for anyone who wants to understand LangChain by solving real coding questions instead of only reading documentation. Each question focuses on one important concept, includes clean Python code, and builds your confidence step by step.

## Why This Repository?

LangChain can feel overwhelming when you are just starting out. There are prompts, models, chains, memory, retrievers, tools, agents, structured outputs, and many moving parts around production-ready LLM apps.

This challenge breaks that journey into 35 focused questions:

- 10 easy questions to learn the fundamentals
- 15 medium questions to build real LLM workflows
- 10 hard questions to master advanced LangChain patterns

By the end, you will have a strong practical understanding of how to build useful AI applications with LangChain.

## What You Will Learn

- How to connect LLMs with LangChain
- How to create prompt templates
- How to build chains using LCEL
- How to parse model outputs
- How to add chat history and memory
- How to work with documents and retrievers
- How to build RAG applications
- How to use tools and agents
- How to structure LangChain apps like real projects
- How to move from beginner examples to advanced workflows

## Repository Structure

```text
35 langchain/
  README.md
  10 easy/
    1.py
    2.py
  15 medium/
    coming soon
  10 hard/
    coming soon
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/35-langchain-master-questions.git
cd 35-langchain-master-questions
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install langchain langchain-core langchain-groq python-dotenv
```

### 4. Add your API key

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_api_key_here
```

### 5. Run any question

```bash
python "10 easy/1.py"
```

## The 35 Questions Roadmap

### Easy: LangChain Basics

| No. | Question | Concept | Status | Link |
| --- | --- | --- | --- | --- |
| 01 | Build a simple chain using `ChatPromptTemplate \| llm \| StrOutputParser` with Groq | LCEL, ChatPromptTemplate, Groq | Done | [Open file](10%20easy/1.py) |
| 02 | Use `MessagesPlaceholder` and maintain multi-turn chat history manually with a list | Chat history, MessagesPlaceholder | Done | [Open file](10%20easy/2.py) |
| 03 | Build a sequential chain using LCEL — output of first prompt feeds into second | Sequential chains, LCEL | Done | [Open file](10%20easy/3.py) |
| 04 | Use `RunnableParallel` to run two different prompts at the same time and compare outputs | RunnableParallel | Done | [Open file](10%20easy/4.py) |
| 05 | Load a PDF with `PyPDFLoader` and print all page contents | PDF loading, PyPDFLoader | Coming soon | Coming soon |
| 06 | Split a document using `RecursiveCharacterTextSplitter` with custom `chunk_size` and `chunk_overlap` | Text splitting | Coming soon | Coming soon |
| 07 | Generate embeddings using `HuggingFaceEmbeddings` (free, no OpenAI key needed) | Embeddings | Coming soon | Coming soon |
| 08 | Store chunks in FAISS and do `similarity_search` for a query | FAISS, similarity search | Coming soon | Coming soon |
| 09 | Use `PydanticOutputParser` to force LLM to return structured JSON | Structured output | Coming soon | Coming soon |
| 10 | Build a `FewShotChatMessagePromptTemplate` with 3 examples | Few-shot prompting | Coming soon | Coming soon |

### Medium: Real-World LangChain Workflows

| No. | Question | Concept | Status | Link |
| --- | --- | --- | --- | --- |
| 11 | Build a full PDF Q&A chatbot — `PyPDFLoader` → chunk → embed → FAISS → retrieval chain in LCEL | PDF RAG, FAISS, LCEL | Coming soon | Coming soon |
| 12 | Build a conversational RAG chatbot that remembers previous questions using `RunnableWithMessageHistory` | Conversational RAG | Coming soon | Coming soon |
| 13 | Use `create_retrieval_chain` with `create_stuff_documents_chain` for document Q&A | Retrieval chains | Coming soon | Coming soon |
| 14 | Implement a multi-document summarizer using `load_summarize_chain` with `map_reduce` | Summarization, map_reduce | Coming soon | Coming soon |
| 15 | Use `RunnableBranch` to route math questions to one prompt and history questions to another | RunnableBranch, routing | Coming soon | Coming soon |
| 16 | Create a custom tool using `@tool` decorator and test it standalone | Tools | Coming soon | Coming soon |
| 17 | Build a ReAct agent using `create_react_agent` with a Wikipedia tool | ReAct agents | Coming soon | Coming soon |
| 18 | Stream LLM responses token by token using `.stream()` in LCEL | Streaming | Coming soon | Coming soon |
| 19 | Use `JsonOutputParser` and chain it after LLM to parse structured output | JSON output parsing | Coming soon | Coming soon |
| 20 | Build a chain over a CSV file using `CSVLoader` + FAISS + retrieval | CSV RAG | Coming soon | Coming soon |
| 21 | Use `RunnableWithMessageHistory` with `ChatMessageHistory` for persistent sessions | Persistent chat history | Coming soon | Coming soon |
| 22 | Build a web search agent using Tavily tool + `create_react_agent` | Search agents | Coming soon | Coming soon |
| 23 | Use `hub.pull` to load a prompt from LangChain hub and plug into your chain | LangChain Hub | Coming soon | Coming soon |
| 24 | Implement `MultiQueryRetriever` to generate multiple search queries for one question | MultiQueryRetriever | Coming soon | Coming soon |
| 25 | Add `RunnableLambda` as a custom step inside an LCEL chain | RunnableLambda, LCEL | Coming soon | Coming soon |

### Hard: Advanced LangChain Projects

| No. | Question | Concept | Status | Link |
| --- | --- | --- | --- | --- |
| 26 | Build a SQL agent using `create_sql_agent` with `SQLDatabaseToolkit` on a SQLite DB | SQL agents | Coming soon | Coming soon |
| 27 | Build a multi-agent pipeline using LangGraph — one node retrieves, another drafts answer | LangGraph, multi-agent workflow | Coming soon | Coming soon |
| 28 | Implement Agentic RAG in LangGraph — agent decides when to retrieve vs answer directly | Agentic RAG | Coming soon | Coming soon |
| 29 | Build a LangGraph state machine with conditional edges and a loop | LangGraph state machines | Coming soon | Coming soon |
| 30 | Create a document grading node in RAG — filter irrelevant chunks before passing to LLM | Document grading | Coming soon | Coming soon |
| 31 | Implement self-query retriever with metadata filters using Chroma | Self-query retriever, Chroma | Coming soon | Coming soon |
| 32 | Deploy a LangChain LCEL chain as a FastAPI endpoint with streaming support | FastAPI, streaming | Coming soon | Coming soon |
| 33 | Build a ReAct agent from scratch using pure LCEL without `create_react_agent` | ReAct, LCEL | Coming soon | Coming soon |
| 34 | Implement reranking of retrieved docs using `CrossEncoderReranker` before passing to LLM | Reranking | Coming soon | Coming soon |
| 35 | Build a full production RAG pipeline — ingest → chunk → embed → store → retrieve → grade → answer → stream | Production RAG | Coming soon | Coming soon |

## How To Follow Along

Start with the easy folder and solve each question in order. Do not rush the early examples. The simple chains, prompts, parsers, and memory patterns are the foundation for everything that comes later.

Recommended flow:

1. Read the question title.
2. Open the matching Python file.
3. Run the code locally.
4. Change the prompt or input.
5. Break something on purpose.
6. Fix it and understand why it works.
7. Move to the next question.

That is where the real learning happens.

## Current Progress

```text
Easy   : 04 / 10 completed
Medium : 00 / 15 completed
Hard   : 00 / 10 completed
Total  : 04 / 35 completed
```

## Requirements

- Python 3.10+
- LangChain
- LangChain Core
- LangChain Groq
- python-dotenv
- A valid Groq API key

## Notes

- This repository uses `ChatGroq` in the current examples.
- You can adapt the same patterns for OpenAI, Anthropic, Gemini, Ollama, or other LangChain-supported providers.
- Keep your API keys inside `.env` and never commit them to GitHub.

## Who Is This For?

This repository is perfect for:

- Beginners learning LangChain from scratch
- Python developers entering the AI application space
- Students building a LangChain portfolio
- Developers preparing for LLM app interviews
- Anyone who prefers learning by building

## Contribution Ideas

You can improve this repository by adding:

- Better explanations for each question
- More provider examples
- Tests for selected workflows
- Diagrams for RAG and agent flows
- Streamlit or FastAPI versions of selected projects

## Final Goal

The goal is simple: by the time you finish all 35 questions, you should be able to look at a LangChain idea and confidently know how to start building it.

If this repository helps you, consider starring it and following the journey as more questions are added.
