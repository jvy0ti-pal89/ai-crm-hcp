from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date


class InteractionBase(BaseModel):
    doctor_name: str = Field(..., example="Dr. Rajesh Sharma")
    hospital: Optional[str] = None
    speciality: Optional[str] = None
    interaction_type: Optional[str] = None
    discussion_notes: Optional[str] = None
    summary: Optional[str] = None
    products: Optional[str] = None
    follow_up_date: Optional[date] = None


class InteractionCreate(InteractionBase):
    pass


class InteractionUpdate(BaseModel):
    doctor_name: Optional[str] = None
    hospital: Optional[str] = None
    speciality: Optional[str] = None
    interaction_type: Optional[str] = None
    discussion_notes: Optional[str] = None
    summary: Optional[str] = None
    products: Optional[str] = None
    follow_up_date: Optional[date] = None


class InteractionOut(InteractionBase):
    id: int
    created_at: Optional[str]

    class Config:
        orm_mode = True


class AITextRequest(BaseModel):
    text: str


class AIExtractResponse(BaseModel):
    doctor_name: Optional[str]
    hospital: Optional[str]
    products: Optional[List[str]]
    follow_up: Optional[str]
    summary: Optional[str]
    raw: Optional[str] = None
