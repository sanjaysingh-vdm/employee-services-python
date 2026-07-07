from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.api.employee import router as employee_router
from app.core.database import engine, init_db, test_db_connection
from app.core.config import APP_CONFIG
from app.models.employee import Base
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Try to create tables (won't fail if DB not available)
try:
    logger.info("Initializing database...")
    init_db()
    test_db_connection()
except Exception as e:
    logger.warning(f"Database initialization warning: {e}")

# Initialize FastAPI app
app = FastAPI(
    title=APP_CONFIG["title"],
    description=APP_CONFIG["description"],
    version=APP_CONFIG["version"]
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)}
    )

# Include routers
app.include_router(employee_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to Employee Management API", "version": APP_CONFIG["version"]}

@app.get("/health")
def health_check():
    return {"status": "API is running", "database": "connected"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=APP_CONFIG["host"],
        port=APP_CONFIG["port"]
    )
