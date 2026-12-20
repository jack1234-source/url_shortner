from pydantic import BaseModel
from typing import Optional

from sqlalchemy import Column, Integer, String
from database import Base, engine

class URL(Base):
    __tablename__ = "urls"

    id: int = Column(Integer, primary_key=True, index=True)
    original_url: str = Column(String, nullable=False)
    short_url: str = Column(String, unique=True, nullable=False)
    click_count: int = Column(Integer, default=0)
