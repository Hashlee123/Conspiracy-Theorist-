import os
import requests
from groq import Groq
from dotenv import load_dotenv

# 1. INFRASTRUCTURE SETUP
load_dotenv()
groq_key = os.environ.get("GROQ_API_KEY")
jina_key = os.environ.get("JINA_API_KEY")

client = Groq(api_key=groq_key)

# 2. THE FORENSIC LAWS
SYSTEM_PROMPT = """
You are a Tier-1 Forensic Intelligence Auditor.
RULES:
1. USE ONLY PROVIDED CONTEXT.
2. If context is empty, say 'ZERO DATA CAPTURED'.
3. CROSS-REFERENCE sources. 
4. CITATION: Every fact must end with [Source URL].
"""

# 3. THE OPTIMIZED INTELLIGENCE ENGINE
def final_lethal_hunt(target):
    print(f"\n[*] INITIATING SEARCH: {target}")
    
    # JINA SEARCH HEADERS (OPTIMIZED FOR HIGH LATENCY)
    headers = {
        "Authorization": f"Bearer {jina_key}",
        "X-Return-Format": "markdown",
        "X-With-Links-Summary": "true" # High-density summary for speed
    }
    
    try:
        print(f"--- PENETRATING WEB VIA JINA (60S TIMEOUT) ---")
        search_url = f"https://s.jina.ai/{target}"
        
        # 60s Timeout to survive international latency
        response = requests.get(search_url, headers=headers, timeout=60)
        
        if response.status_code != 200:
            return f"ACCESS DENIED: JINA ERROR {response.status_code}"
            
        aggregate_context = response.text
        
    except requests.exceptions.Timeout:
        return "NETWORK FAILURE: LATENCY TOO HIGH. INCREASE TIMEOUT OR CHECK CONNECTION."
    except Exception as e:
        return f"CRITICAL FAILURE: {e}"

    # GUARDRAIL
    if len(aggregate_context) < 300:
        return "INSUFFICIENT INTELLIGENCE: NO DATA FOUND FOR THIS TARGET."

    # 4. THE INFERENCE (THE TRUTH PROCESSOR)
    print(f"--- ANALYZING DATA WITH LLAMA 3.3 70B ---")
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Target: {target}\n\nContext:\n{aggregate_context[:11000]}"}
            ],
            model="llama-3.3-70b-versatile",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"INFERENCE ERROR: {e}"

# 5. COMMAND EXECUTION
if __name__ == "__main__":
    query = input("Enter Intelligence Target: ")
    report = final_lethal_hunt(query)
    
    print("\n" + "="*60)
    print(" STRATEGIC INTELLIGENCE BRIEFING")
    print("="*60)
    print(report)