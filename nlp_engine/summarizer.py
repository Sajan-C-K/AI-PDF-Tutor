import re
from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def summarize_text(text, max_length=200):
    """Summarize text using Gemini AI"""
    if not text or len(text.strip()) == 0:
        return "No text to summarize."
    
    prompt = f"""
Summarize the following text in {max_length} words or less. 
Be concise and capture the main ideas.

TEXT:
{text}

SUMMARY:
"""
    
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text

def extract_key_points(text, num_points=5):
    """Extract key points from text using Gemini AI"""
    if not text or len(text.strip()) == 0:
        return []
    
    prompt = f"""
Extract the {num_points} most important key points from the following text.
Format each point as a bullet point.

TEXT:
{text}

KEY POINTS:
"""
    
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )
    
    # Parse response into list of points
    points = [point.strip() for point in response.text.split('\n') if point.strip()]
    return points[:num_points]

def get_simple_summary(text):
    """Get a simple one-sentence summary"""
    if not text or len(text.strip()) == 0:
        return "No text provided."
    
    # Simple fallback method: split into sentences and return first significant one
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    sentences = [s for s in sentences if len(s.split()) > 4]
    
    return sentences[0] if sentences else "Unable to summarize."
