import os
import json
import requests
from django.conf import settings

def get_api_key():
    return getattr(settings, 'GEMINI_API_KEY', os.environ.get('GEMINI_API_KEY', ''))

def call_gemini(prompt):
    api_key = get_api_key()
    if not api_key:
        print("GEMINI_API_KEY is missing.")
        return None
        
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    headers = {'Content-Type': 'application/json'}
    data = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.2}
    }
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            return result['candidates'][0]['content']['parts'][0]['text'].strip()
        else:
            print(f"Gemini HTTP Error: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Gemini Request Failed: {e}")
        return None

def detect_duplicate(new_description, recent_complaints_text):
    if not recent_complaints_text:
        return False, ""
        
    prompt = f"""
    You are an AI assistant for a campus complaint management system.
    A student is submitting a new complaint with this description:
    "{new_description}"
    
    Here is a numbered list of recent complaints already submitted by others:
    {recent_complaints_text}
    
    Does the new complaint describe the EXACT SAME specific problem (e.g., same broken item in the same location)? 
    If YES, reply ONLY with the exact Title of the matching recent complaint.
    If NO, reply ONLY with "NO". Do not explain.
    """
    
    try:
        text = call_gemini(prompt)
        if not text or text.startswith("NO") or "NO" in text[:5]:
            return False, ""
        return True, text
    except Exception as e:
        print(f"AI Dup Detect Error: {str(e)}")
        return False, ""

def categorize_priority(description):
    prompt = f"""
    You are an emergency triage AI for campus facilities.
    Read the following complaint description:
    "{description}"
    
    Analyze the urgency. 
    Property damage (e.g., flooding, fire, massive leaks), severe safety hazards, or major infrastructure failure = High.
    Disruptive but not dangerous (e.g., broken AC, no internet) = Medium.
    Minor issues (e.g., flickering light, squeaky door, aesthetic damage) = Low.
    
    Reply with ONLY ONE WORD: 'High', 'Medium', or 'Low'.
    """
    
    try:
        text = call_gemini(prompt)
        if text:
            priority = text.strip().capitalize()
            if priority in ["High", "Medium", "Low"]:
                return priority
        return None
    except Exception as e:
        print(f"AI Priority Error: {str(e)}")
        return None

def draft_admin_reply(student_name, complaint_title, complaint_desc):
    api_key = get_api_key()
    if not api_key:
        return "System Warning: Gemini API Key not configured. AI drafting disabled."
        
    prompt = f"""
    You are a professional administration representative for CampusCare.
    A student named "{student_name}" submitted a complaint titled "{complaint_title}".
    Their description:
    "{complaint_desc}"
    
    Write a brief, empathetic, and professional resolution message (3-4 sentences max) explaining that our team has addressed or is actively working to resolve their issue. Do not include subject lines. Keep it warm but official.
    """
    
    try:
        text = call_gemini(prompt)
        if text:
            return text
        return "System Error: Failed to generate response from Gemini API."
    except Exception as e:
        return f"System Error: Failed to generate response. ({str(e)})"
