from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.sql import func
from backend.database import Base

class ComplianceFramework(Base):
    __tablename__ = "compliance_frameworks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    description = Column(Text)
    rules = Column(Text)  # JSON serialized rules
    is_enabled = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class DataPrivacyPolicy(Base):
    __tablename__ = "data_privacy_policies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, index=True)
    description = Column(Text)
    gdpr_enabled = Column(Boolean, default=True)
    ccpa_enabled = Column(Boolean, default=True)
    data_retention_days = Column(Integer, default=90)
    encryption_enabled = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    action = Column(String(255))
    resource_type = Column(String(100))
    resource_id = Column(Integer)
    details = Column(Text)  # JSON serialized details
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
