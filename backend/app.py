from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import chatbot, admin, compliance, auth
from backend.database import engine, Base
from backend.config import settings

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LLM Doc Chatbot with RBAC",
    description="Role-based chatbot with compliance and data privacy features",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["authentication"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["chatbot"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
app.include_router(compliance.router, prefix="/api/compliance", tags=["compliance"])

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
