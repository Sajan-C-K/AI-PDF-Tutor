def simplify_answer(text):
    sentences = text.split(".")
    simplified = []

    for s in sentences:
        if len(s.split()) < 25:
            simplified.append(s.strip())

    return ". ".join(simplified)
