from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session
from backend.auth.permissions import get_current_user, require_role
from backend.auth.roles import Role
from backend.database import get_db
from backend.models.user import User
from backend.models.template import Template

router = APIRouter()

class TemplateCreate(BaseModel):
    name: str
    description: str
    content: str
    format_version: str
    style_guide: str

class TemplateUpdate(BaseModel):
    description: str
    content: str
    format_version: str
    style_guide: str

@router.post("/templates", response_model=dict)
async def create_template(
    template: TemplateCreate,
    current_user: User = Depends(require_role(Role.DEVELOPER, Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db)
):
    """Create new template (DEVELOPER and above)"""
    
    new_template = Template(
        name=template.name,
        description=template.description,
        content=template.content,
        format_version=template.format_version,
        style_guide=template.style_guide,
        created_by=current_user.id
    )
    
    db.add(new_template)
    db.commit()
    db.refresh(new_template)
    
    return {
        "id": new_template.id,
        "name": new_template.name,
        "created_by": new_template.created_by,
        "is_approved": new_template.is_approved,
        "message": "Template created successfully"
    }

@router.get("/templates")
async def list_templates(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """List all templates"""
    
    templates = db.query(Template).all()
    
    return {
        "total": len(templates),
        "templates": [
            {
                "id": t.id,
                "name": t.name,
                "description": t.description,
                "format_version": t.format_version,
                "is_approved": t.is_approved,
                "created_at": t.created_at.isoformat() if t.created_at else None
            }
            for t in templates
        ]
    }

@router.put("/templates/{template_id}", response_model=dict)
async def update_template(
    template_id: int,
    template_data: TemplateUpdate,
    current_user: User = Depends(require_role(Role.DEVELOPER, Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db)
):
    """Update template"""
    
    template = db.query(Template).filter(Template.id == template_id).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found"
        )
    
    template.description = template_data.description
    template.content = template_data.content
    template.format_version = template_data.format_version
    template.style_guide = template_data.style_guide
    
    db.commit()
    
    return {"message": "Template updated successfully", "template_id": template_id}

@router.post("/templates/{template_id}/approve")
async def approve_template(
    template_id: int,
    current_user: User = Depends(require_role(Role.PROGRAM_MANAGER, Role.ADMIN)),
    db: Session = Depends(get_db)
):
    """Approve template (PROGRAM_MANAGER and above)"""
    
    template = db.query(Template).filter(Template.id == template_id).first()
    
    if not template:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Template not found"
        )
    
    template.is_approved = True
    template.approved_by = current_user.id
    
    db.commit()
    
    return {"message": "Template approved successfully", "template_id": template_id}
