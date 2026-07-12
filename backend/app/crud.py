from sqlalchemy.orm import Session
from . import models, schemas
from datetime import datetime


def create_interaction(db: Session, interaction: schemas.InteractionCreate):
    db_obj = models.Interaction(
        doctor_name=interaction.doctor_name,
        hospital=interaction.hospital,
        speciality=interaction.speciality,
        interaction_type=interaction.interaction_type,
        discussion_notes=interaction.discussion_notes,
        summary=interaction.summary,
        products=interaction.products,
        follow_up_date=interaction.follow_up_date,
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj


def get_interaction(db: Session, interaction_id: int):
    return (
        db.query(models.Interaction)
        .filter(models.Interaction.id == interaction_id)
        .first()
    )


def update_interaction(db: Session, interaction_id: int, updates: dict):
    obj = (
        db.query(models.Interaction)
        .filter(models.Interaction.id == interaction_id)
        .first()
    )
    if not obj:
        return None
    for k, v in updates.items():
        if hasattr(obj, k) and v is not None:
            setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def search_interactions(
    db: Session, doctor_name: str = None, hospital: str = None, limit: int = 50
):
    q = db.query(models.Interaction)
    if doctor_name:
        q = q.filter(models.Interaction.doctor_name.ilike(f"%{doctor_name}%"))
    if hospital:
        q = q.filter(models.Interaction.hospital.ilike(f"%{hospital}%"))
    return q.order_by(models.Interaction.created_at.desc()).limit(limit).all()
