from pathlib import Path
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

BASE_DIR = Path(__file__).resolve().parent

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    str(BASE_DIR / "rag" / "faiss_index"),
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

llm = OllamaLLM(model="llama3.2:1b", temperature=0)

prompt = ChatPromptTemplate.from_template("""
You are StockPulse Lite's retail assistant.
Answer using only the context below.
If the answer is not in the context, say you don't have enough information.

Context:
{context}

Question:
{question}
""")


def ask_question(question):
    docs = retriever.invoke(question)

    context = "\n\n".join(doc.page_content for doc in docs)

    sources = list(set(
        doc.metadata.get("source", "Unknown") for doc in docs
    ))

    formatted_prompt = prompt.format(
        context=context,
        question=question
    )

    answer = llm.invoke(formatted_prompt)

    return answer, sources


if __name__ == "__main__":
    question = "What is Average Order Value?"
    answer, sources = ask_question(question)

    print("Question:", question)
    print("Answer:", answer)
    print("Sources:", sources)