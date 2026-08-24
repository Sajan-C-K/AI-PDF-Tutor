from google import genai
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Initialize client only if API key is available
if api_key and api_key != "your_gemini_api_key_here":
    client = genai.Client(api_key=api_key)
else:
    client = None

def generate_answer(pdf_text, question):
    if client is None:
        return """
        ⚠️ **API Key Not Configured**
        
        To use this application, please:
        1. Get your free Google Gemini API key from: https://aistudio.google.com/app/apikey
        2. Add it to the `.env` file in the project root
        3. Replace 'your_gemini_api_key_here' with your actual API key
        4. Restart the application
        
        Example `.env`:
        GEMINI_API_KEY=AIzaSyD... (your key here)
        """
    
    prompt = f"""
You are an expert teacher.

Use the PDF content below to answer the question.
Explain clearly in simple language.
Give a real-world example.

PDF CONTENT:
{pdf_text}

QUESTION:
{question}

ANSWER:
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )


    return response.text
