from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Enum
from sqlalchemy.sql import func
from backend.database import Base

class Template(Base):
    __tablename__ = "templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    description = Column(Text)
    content = Column(Text)  # Template content
    format_version = Column(String(50))
    style_guide = Column(Text)
    is_approved = Column(Boolean, default=False)
    created_by = Column(Integer)  # User ID
    approved_by = Column(Integer, nullable=True)  # User ID
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
