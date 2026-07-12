from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, schemas, database, agent, tools
from fastapi import FastAPI
from .langgraph import run

router = APIRouter()


@router.post("/interactions/", response_model=schemas.InteractionOut)
def create_interaction(
    structured: schemas.InteractionCreate, db: Session = Depends(database.get_db)
):
    return crud.create_interaction(db, structured)


@router.post("/interactions/ai", response_model=schemas.AIExtractResponse)
def ai_extract(text_req: schemas.AITextRequest):
    # Use agent to extract structured data from free text
    res = run(text_req.text)
    return res["result"]


@router.post("/chat", response_model=schemas.AIExtractResponse)
def chat_extract(text_req: schemas.AITextRequest):
    return tools.tool_log_interaction_extract(text_req.text)


@router.put("/interactions/{interaction_id}", response_model=schemas.InteractionOut)
def edit_interaction(
    interaction_id: int,
    updates: schemas.InteractionUpdate,
    db: Session = Depends(database.get_db),
):
    obj = crud.update_interaction(db, interaction_id, updates.dict())
    if not obj:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return obj


@router.get("/interactions/{interaction_id}", response_model=schemas.InteractionOut)
def get_interaction(interaction_id: int, db: Session = Depends(database.get_db)):
    obj = crud.get_interaction(db, interaction_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return obj


@router.get("/interactions/", response_model=list[schemas.InteractionOut])
def search_interactions(
    doctor_name: str | None = None,
    hospital: str | None = None,
    db: Session = Depends(database.get_db),
):
    return crud.search_interactions(db, doctor_name=doctor_name, hospital=hospital)


@router.get("/interactions/{interaction_id}/summary")
def summarize_interaction(interaction_id: int, db: Session = Depends(database.get_db)):
    obj = crud.get_interaction(db, interaction_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Interaction not found")
    notes = obj.discussion_notes or obj.summary or ""
    return {"summary": agent.summarize_text(notes)}


@router.get("/interactions/{interaction_id}/followup_suggestions")
def followup_suggestions(interaction_id: int, db: Session = Depends(database.get_db)):
    obj = crud.get_interaction(db, interaction_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Interaction not found")
    notes = (obj.discussion_notes or "") + "\n" + (obj.summary or "")
    return {"suggestions": agent.suggest_followups(notes)}


@router.post("/agent")
def run_agent(request: schemas.AITextRequest):
    return run(request.text)
