import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.routes import router
from backend.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.API_VERSION
)

# PRODUCTION CORS CONFIGURATION
# We read allowed origins from an environment variable.
# If not set, it defaults to a safe list or "*" for initial setup.
env_origins = os.getenv("ALLOWED_ORIGINS", "")
if env_origins:
    origins = [origin.strip() for origin in env_origins.split(",")]
else:
    # Fallback for initial deployment (Update this later!)
    origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "online", "message": "Company AI Backend is running"}

app.include_router(router, prefix="/api/v1")

if __name__ == "__main__":
    import uvicorn
    # Render provides the PORT variable
    port = int(os.environ.get("PORT", 8000))
    # Host 0.0.0.0 is mandatory for cloud deployments
    uvicorn.run("backend.main:app", host="0.0.0.0", port=port)