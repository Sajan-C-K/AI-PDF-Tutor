def chunk_text(text, size=4):
    sentences = text.split(".")
    chunks = []

    for i in range(0, len(sentences), size):
        chunk = ". ".join(sentences[i:i+size]).strip()
        if len(chunk.split()) > 20:
            chunks.append(chunk)

    return chunks
