from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.auth.permissions import get_current_user, require_role
from backend.auth.roles import Role
from backend.database import get_db
from backend.models.user import User
from backend.models.compliance import ComplianceFramework, DataPrivacyPolicy, AuditLog
import json

router = APIRouter()

class ComplianceFrameworkCreate(BaseModel):
    name: str
    description: str
    rules: dict

class DataPrivacyPolicyCreate(BaseModel):
    name: str
    description: str
    gdpr_enabled: bool = True
    ccpa_enabled: bool = True
    data_retention_days: int = 90
    encryption_enabled: bool = True

@router.post("/frameworks")
async def create_compliance_framework(
    framework: ComplianceFrameworkCreate,
    current_user: User = Depends(require_role(Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db)
):
    """Create compliance framework (PROGRAM_MANAGER and above)"""
    
    new_framework = ComplianceFramework(
        name=framework.name,
        description=framework.description,
        rules=json.dumps(framework.rules)
    )
    
    db.add(new_framework)
    db.commit()
    db.refresh(new_framework)
    
    return {
        "id": new_framework.id,
        "name": new_framework.name,
        "message": "Compliance framework created successfully"
    }

@router.get("/frameworks")
async def list_compliance_frameworks(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all compliance frameworks"""
    
    frameworks = db.query(ComplianceFramework).all()
    
    return {
        "total": len(frameworks),
        "frameworks": [
            {
                "id": f.id,
                "name": f.name,
                "description": f.description,
                "is_enabled": f.is_enabled,
                "created_at": f.created_at.isoformat() if f.created_at else None
            }
            for f in frameworks
        ]
    }

@router.post("/privacy-policies")
async def create_privacy_policy(
    policy: DataPrivacyPolicyCreate,
    current_user: User = Depends(require_role(Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db)
):
    """Create data privacy policy (PROGRAM_MANAGER and above)"""
    
    new_policy = DataPrivacyPolicy(
        name=policy.name,
        description=policy.description,
        gdpr_enabled=policy.gdpr_enabled,
        ccpa_enabled=policy.ccpa_enabled,
        data_retention_days=policy.data_retention_days,
        encryption_enabled=policy.encryption_enabled
    )
    
    db.add(new_policy)
    db.commit()
    db.refresh(new_policy)
    
    return {
        "id": new_policy.id,
        "name": new_policy.name,
        "message": "Privacy policy created successfully"
    }

@router.get("/privacy-policies")
async def list_privacy_policies(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all privacy policies"""
    
    policies = db.query(DataPrivacyPolicy).all()
    
    return {
        "total": len(policies),
        "policies": [
            {
                "id": p.id,
                "name": p.name,
                "gdpr_enabled": p.gdpr_enabled,
                "ccpa_enabled": p.ccpa_enabled,
                "data_retention_days": p.data_retention_days,
                "encryption_enabled": p.encryption_enabled
            }
            for p in policies
        ]
    }

@router.get("/audit-logs")
async def get_audit_logs(
    current_user: User = Depends(require_role(Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db),
    limit: int = 50
):
    """Get audit logs (PROGRAM_MANAGER and above)"""
    
    logs = db.query(AuditLog).order_by(AuditLog.timestamp.desc()).limit(limit).all()
    
    return {
        "total": len(logs),
        "logs": [
            {
                "id": log.id,
                "user_id": log.user_id,
                "action": log.action,
                "resource_type": log.resource_type,
                "resource_id": log.resource_id,
                "timestamp": log.timestamp.isoformat() if log.timestamp else None
            }
            for log in logs
        ]
    }
