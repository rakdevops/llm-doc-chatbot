from enum import Enum
from typing import Set

class Role(str, Enum):
    END_USER = "end_user"
    TESTER = "tester"
    DEVELOPER = "developer"
    PROGRAM_MANAGER = "program_manager"
    ADMIN = "admin"

# Role hierarchy and permissions
ROLE_PERMISSIONS = {
    Role.END_USER: {
        "chat:read",
        "chat:create",
        "history:read",
    },
    Role.TESTER: {
        "chat:read",
        "chat:create",
        "history:read",
        "test:create",
        "test:read",
        "template:read",
        "compliance:read",
    },
    Role.DEVELOPER: {
        "chat:read",
        "chat:create",
        "history:read",
        "test:create",
        "test:read",
        "template:read",
        "template:create",
        "template:update",
        "format:update",
        "style:update",
        "compliance:read",
        "chatbot:deploy",
    },
    Role.PROGRAM_MANAGER: {
        "chat:read",
        "chat:create",
        "history:read",
        "test:create",
        "test:read",
        "template:read",
        "template:create",
        "template:update",
        "template:approve",
        "format:update",
        "style:update",
        "compliance:read",
        "compliance:update",
        "compliance:approve",
        "policy:create",
        "policy:update",
        "chatbot:deploy",
        "user:manage",
    },
    Role.ADMIN: {
        "*",  # All permissions
    },
}

def get_role_permissions(role: Role) -> Set[str]:
    """Get all permissions for a given role"""
    return ROLE_PERMISSIONS.get(role, set())

def has_permission(role: Role, permission: str) -> bool:
    """Check if role has specific permission"""
    permissions = get_role_permissions(role)
    return "*" in permissions or permission in permissions
