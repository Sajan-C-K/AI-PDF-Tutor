import numpy as np
from openai import OpenAI
from storage.vector_store import load_vectors

client = OpenAI()

def answer_question(question):
    index, chunks = load_vectors()

    if index is None or not chunks:
        return "No PDF knowledge loaded. Please upload a PDF first."

    # Create embedding for the question
    q_emb = client.embeddings.create(
        model="text-embedding-3-small",
        input=question
    ).data[0].embedding

    # Search top 3 relevant chunks
    D, I = index.search(np.array([q_emb]), k=3)
    context = "\n".join([chunks[i] for i in I[0]])

    # Generate final answer
    prompt = f"""
You are a patient teacher.

Using ONLY the context below:
- Answer the question clearly
- Explain step by step
- Give a real-world example

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    return response.choices[0].message.content
