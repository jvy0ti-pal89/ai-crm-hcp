"""Tool implementations used by the LangGraph orchestrator.

Each tool is a thin wrapper around CRUD/database or agent helper functions.
These are intended to be invoked by the LangGraph layer.
"""

from typing import Optional
from sqlalchemy.orm import Session
from . import crud, agent, schemas


def tool_log_interaction_extract(text: str) -> dict:
    """Run extraction on free text and return structured fields but do NOT persist.

    This simulates a "Log Interaction" tool in read-only mode (extract-only).
    """
    extracted = agent.extract_structured_from_text(text)
    # attach raw input for reference
    extracted["raw_text"] = text
    return extracted


def tool_log_interaction_create(db: Session, extracted: dict) -> dict:
    """Create a persisted interaction from an extracted dict.

    Expects keys matching InteractionCreate. Returns created object.
    """
    payload = {
        "doctor_name": extracted.get("doctor_name") or "",
        "hospital": extracted.get("hospital"),
        "speciality": extracted.get("speciality"),
        "interaction_type": extracted.get("interaction_type"),
        "discussion_notes": extracted.get("discussion_notes")
        or extracted.get("raw_text"),
        "summary": extracted.get("summary"),
        "products": (
            ", ".join(extracted.get("products"))
            if isinstance(extracted.get("products"), list)
            else extracted.get("products")
        ),
        "follow_up_date": None,
    }
    interaction = crud.create_interaction(db, schemas.InteractionCreate(**payload))
    return interaction


def tool_edit_interaction(db: Session, interaction_id: int, updates: dict):
    return crud.update_interaction(db, interaction_id, updates)


def tool_search_interactions(
    db: Session,
    doctor_name: Optional[str] = None,
    hospital: Optional[str] = None,
    limit: int = 50,
):
    return crud.search_interactions(
        db, doctor_name=doctor_name, hospital=hospital, limit=limit
    )


def tool_summarize_interaction(db: Session, interaction_id: int):
    obj = crud.get_interaction(db, interaction_id)
    if not obj:
        return None
    notes = obj.discussion_notes or obj.summary or ""
    return {"summary": agent.summarize_text(notes)}


def tool_followup_suggestions(db: Session, interaction_id: int):
    obj = crud.get_interaction(db, interaction_id)
    if not obj:
        return None
    notes = (obj.discussion_notes or "") + "\n" + (obj.summary or "")
    return {"suggestions": agent.suggest_followups(notes)}
