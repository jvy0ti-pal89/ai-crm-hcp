from sqlalchemy import Column, Integer, String, Text, Date, DateTime
from sqlalchemy.sql import func
from .database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String(256), nullable=False)
    hospital = Column(String(256), nullable=True)
    speciality = Column(String(128), nullable=True)
    interaction_type = Column(String(64), nullable=True)
    discussion_notes = Column(Text, nullable=True)
    summary = Column(Text, nullable=True)
    products = Column(String(512), nullable=True)
    follow_up_date = Column(Date, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
