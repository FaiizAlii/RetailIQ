import os
import re
from pathlib import Path

from langchain_groq import ChatGroq

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_FILE = BASE_DIR / "knowledge_base" / "retail_guide.txt"


# Load Knowledge Base
with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
    knowledge = file.read()


# Split text into chunks
def create_chunks(text, size=500, overlap=50):

    chunks = []

    for start in range(0, len(text), size - overlap):
        chunk = text[start:start + size]

        if chunk.strip():
            chunks.append(chunk)

    return chunks


chunks = create_chunks(knowledge)


# Retrieve relevant information
def retrieve(question, k=3):

    words = set(re.findall(r"\w+", question.lower()))

    scores = []

    for chunk in chunks:

        chunk_words = set(
            re.findall(r"\w+", chunk.lower())
        )

        score = len(words.intersection(chunk_words))

        scores.append((score, chunk))

    scores.sort(key=lambda x: x[0], reverse=True)

    results = [
        chunk for score, chunk in scores[:k]
        if score > 0
    ]

    return results


# Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


# Ask Question
def ask_question(question):

    docs = retrieve(question)

    context = "\n\n".join(docs)

    prompt = f"""
You are RetailIQ's AI assistant.

You can answer questions about:
- Artificial Intelligence
- Machine Learning
- Data Science
- Python and programming
- Technology
- Retail and business analytics
- Data cleaning
- The RetailIQ project

Instructions:

1. Answer general knowledge questions using your own knowledge.
2. Use the provided context when it is relevant.
3. Never invent live sales figures or dataset statistics.
4. If specific retail information is unavailable, explain that clearly.
5. Give clear, accurate and easy-to-understand answers.
6. Do not claim that information came from a source
   unless that source was actually used.

Knowledge Base Context:

{context}

Question:

{question}

Answer:
"""

    response = llm.invoke(prompt)

    # Source attribution
    if docs:
        sources = ["retail_guide.txt"]
    else:
        sources = ["General AI Knowledge"]

    return response.content, sources


# Testing
if __name__ == "__main__":

    question = "What is Artificial Intelligence?"

    answer, sources = ask_question(question)

    print("Question:", question)
    print("Answer:", answer)
    print("Sources:", sources)
