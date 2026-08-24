import re
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def answer_question(pdf_text, question):
    sentences = re.split(r'(?<=[.!?])\s+', pdf_text)
    sentences = [s for s in sentences if len(s.split()) > 5]

    if not sentences:
        return "No meaningful content found in the document."

    sentence_embeddings = model.encode(sentences, convert_to_tensor=True)
    question_embedding = model.encode(question, convert_to_tensor=True)

    scores = util.cos_sim(question_embedding, sentence_embeddings)[0]
    top_indices = scores.argsort(descending=True)[:3]

    best_sentences = [sentences[i] for i in top_indices]

    return " ".join(best_sentences)
