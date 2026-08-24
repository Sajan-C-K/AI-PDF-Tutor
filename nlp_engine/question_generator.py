from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_flashcards(text, num_cards=5):
    """Generate flashcards from text using Gemini AI"""
    if not text or len(text.strip()) == 0:
        return []
    
    prompt = f"""
Create {num_cards} flashcards from the following text.
For each flashcard, provide a question and answer.
Format as: QUESTION: ... | ANSWER: ...

TEXT:
{text}

FLASHCARDS:
"""
    
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    
    # Parse flashcards
    flashcards = []
    lines = response.text.split('\n')
    
    for line in lines:
        if 'QUESTION:' in line and 'ANSWER:' in line:
            parts = line.split('|')
            if len(parts) == 2:
                question = parts[0].replace('QUESTION:', '').strip()
                answer = parts[1].replace('ANSWER:', '').strip()
                flashcards.append({
                    "question": question,
                    "answer": answer
                })
    
    return flashcards[:num_cards]

def generate_quiz_questions(text, num_questions=3):
    """Generate quiz questions from text"""
    if not text or len(text.strip()) == 0:
        return []
    
    prompt = f"""
Generate {num_questions} multiple-choice quiz questions based on the following text.
For each question, provide 4 options (A, B, C, D) and the correct answer.
Format as: QUESTION: ... | OPTIONS: A) ... | B) ... | C) ... | D) ... | ANSWER: ...

TEXT:
{text}

QUIZ QUESTIONS:
"""
    
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text

def generate_discussion_questions(text, num_questions=3):
    """Generate discussion questions for deeper understanding"""
    if not text or len(text.strip()) == 0:
        return []
    
    prompt = f"""
Generate {num_questions} thoughtful discussion questions that encourage critical thinking
about the following text. These should require analysis and synthesis, not just recall.

TEXT:
{text}

DISCUSSION QUESTIONS:
"""
    
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    
    # Parse questions
    questions = [q.strip() for q in response.text.split('\n') if q.strip() and len(q.strip()) > 10]
    return questions[:num_questions]
