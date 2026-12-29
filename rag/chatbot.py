import os
from pathlib import Path

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

BASE_DIR = Path(__file__).resolve().parent

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load FAISS Database
vectorstore = FAISS.load_local(
    str(BASE_DIR / "rag" / "faiss_index"),
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)

# Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# Prompt
prompt = ChatPromptTemplate.from_template("""
You are RetailIQ's AI retail assistant.

Answer using only the provided context.
If the answer is not available in the context,
say you don't have enough information.

Context:
{context}

Question:
{question}
""")

def ask_question(question):

    docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    sources = list(set(
        doc.metadata.get("source", "Unknown")
        for doc in docs
    ))

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content, sources


if __name__ == "__main__":

    question = "What is Average Order Value?"

    answer, sources = ask_question(question)

    print("Question:", question)
    print("Answer:", answer)
    print("Sources:", sources)