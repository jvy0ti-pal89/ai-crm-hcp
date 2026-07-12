import os
import json
import re
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Initialize Groq LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)


def heuristic_extract(text: str) -> dict:
    """Simple fallback extractor if LLM fails."""

    doctor = ""
    hospital = ""
    follow_up = ""

    doctor_match = re.search(r"Dr\.?\s+[A-Za-z ]+", text)
    if doctor_match:
        doctor = doctor_match.group(0).strip()

    hospital_match = re.search(
        r"(Apollo|Fortis|Max|AIIMS|Medanta|Hospital)[A-Za-z ]*",
        text,
        re.IGNORECASE,
    )
    if hospital_match:
        hospital = hospital_match.group(0).strip()

    follow_match = re.search(
        r"(next\s+\w+|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})",
        text,
        re.IGNORECASE,
    )
    if follow_match:
        follow_up = follow_match.group(0)

    return {
        "doctor_name": doctor,
        "hospital": hospital,
        "speciality": "",
        "interaction_type": "",
        "products": [],
        "summary": text[:200],
        "follow_up": follow_up,
        "raw": text,
    }


def extract_structured_from_text(text: str) -> dict:
    """
    Extract structured CRM interaction details using Groq.
    Falls back to heuristic extraction if anything fails.
    """

    prompt = f"""
You are an AI CRM assistant for pharmaceutical sales representatives.

Extract the following fields from the meeting notes.

Return ONLY valid JSON.

JSON format:

{{
    "doctor_name":"",
    "hospital":"",
    "speciality":"",
    "interaction_type":"",
    "products":[],
    "summary":"",
    "follow_up":""
}}

Meeting Notes:

{text}
"""

    try:
        response = llm.invoke(prompt)

        content = response.content.strip()

        # Remove markdown code fences if present
        content = content.replace("```json", "").replace("```", "").strip()

        data = json.loads(content)

        data["raw"] = text

        return data

    except Exception as e:
        print(f"Groq extraction failed: {e}")

        return heuristic_extract(text)


def summarize_text(text: str) -> str:
    """
    Generate a concise summary of meeting notes.
    """
    prompt = f"""
Summarize the following HCP interaction in 2-3 sentences.

{text}
"""

    try:
        response = llm.invoke(prompt)
        return response.content.strip()
    except Exception:
        return text[:200]


def suggest_followups(text: str):
    """
    Generate follow-up recommendations.
    """
    prompt = f"""
You are an AI CRM assistant.

Based on the following HCP interaction, suggest 3 follow-up actions.

Interaction:

{text}

Return the answer as bullet points.
"""

    try:
        response = llm.invoke(prompt)

        suggestions = [
            s.strip("-• ") for s in response.content.split("\n") if s.strip()
        ]

        return suggestions

    except Exception:
        return [
            "Schedule a follow-up meeting.",
            "Share product information.",
            "Send pricing details.",
        ]
