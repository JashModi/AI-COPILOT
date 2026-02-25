# AI logic
import json
from dotenv import load_dotenv
from openai import OpenAI
from vector_store import search_similar

load_dotenv()

client = OpenAI()

def analyze_ticket(ticket):

    # memory
    similar = search_similar(ticket)

    context = ""
    for t in similar:
        context += f"Ticket: {t.page_content}\nResolution: {t.metadata['resolution']}\n\n"

    # prompt
    prompt = f"""
Analyze IT support ticket.

Ticket:
{ticket}

Context:
{context}

Return JSON only:
{{
"category":"",
"priority":"",
"confidence":0,
"suggested_resolution":"",
"escalation_required":false,
"user_response":""
}}
"""

    # AI call
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[{"role": "user", "content": prompt}]
    )

    text = res.choices[0].message.content.strip()

    # clean markdown
    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except:
        return {"error": text}