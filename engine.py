import os
import json
import requests
import urllib.parse
import google.generativeai as genai # <--- NEW POWER SOURCE
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# INITIALIZE GROQ (The Hunter)
groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
jina_key = os.environ.get("JINA_API_KEY")

# INITIALIZE GEMINI (The Librarian)
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
gemini_model = genai.GenerativeModel("gemini-3-flash-preview") # High speed, high limits

def extract_entities(report_text):
    print("--- INITIATING GEMINI PRECISION HARVEST ---")
    
    prompt = f"""
    EXTRACT ALL RELATIONSHIPS FROM THE TEXT.
    OUTPUT ONLY VALID JSON.
    FORMAT: {{"entities": [{{"subject": "A", "relation": "LINK", "object": "B"}}]}}
    
    TEXT:
    {report_text}
    """
    
    try:
        # GEMINI FORCED JSON MODE
        response = gemini_model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        
        data = json.loads(response.text)
        entities = data.get("entities", [])
        print(f" [+] GEMINI HARVESTED {len(entities)} NODES")
        return entities
        
    except Exception as e:
        print(f" [!] GEMINI EXTRACTION FAILED: {e}")
        return []

def final_lethal_hunt(target):
    # GROQ REMAINS THE HUNTER
    encoded_target = urllib.parse.quote(target)
    search_url = f"https://s.jina.ai/{encoded_target}"
    headers = {"Authorization": f"Bearer {jina_key}", "X-Return-Format": "markdown"}
    
    try:
        res = requests.get(search_url, headers=headers, timeout=60)
        context = " ".join(res.text.split())[:15000]
        
        completion = groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a Tier-1 Forensic Auditor. Use citations [Source URL]."},
                {"role": "user", "content": f"Target: {target}\n\nContext: {context}"}
            ],
            model="llama-3.3-70b-versatile"
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"ERROR: {e}"