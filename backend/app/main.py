from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta

# Import your modules
from app.db.database import SessionLocal, engine, test_connection, check_tables_exist
from app.db import models
from app.db import crud
from app.schemas import call

# Create the FastAPI app instance
app = FastAPI(
    title="AI Phone Agent API",
    version="1.0.0",
    description="API for AI Phone Agent Dashboard and Management"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Health check endpoint
@app.get("/")
async def root():
    return {
        "message": "AI Phone Agent API is running",
        "version": "1.0.0",
        "docs": "/docs",
        "database": "Connected to existing call_logs and transcriptions"
    }

@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    try:
        # Test database connection
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection error: {str(e)}"
        )

# Call Log endpoints
@app.get("/call-logs", response_model=List[call.CallLog])
async def get_call_logs(
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    caller: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get paginated list of call logs with optional filtering
    """
    query = db.query(models.CallLog)
    
    if status:
        query = query.filter(models.CallLog.status == status)
    if caller:
        query = query.filter(models.CallLog.caller.ilike(f"%{caller}%"))
    
    call_logs = query.order_by(models.CallLog.timestamp.desc()).offset(skip).limit(limit).all()
    return call_logs

@app.get("/call-logs/{call_log_id}", response_model=call.CallLog)
async def get_call_log(call_log_id: int, db: Session = Depends(get_db)):
    """
    Get a specific call log by ID
    """
    db_call_log = crud.get_call_log(db, call_log_id=call_log_id)
    if db_call_log is None:
        raise HTTPException(status_code=404, detail="Call log not found")
    return db_call_log

@app.get("/call-logs/{call_log_id}/transcriptions", response_model=List[call.Transcription])
async def get_call_transcriptions(call_log_id: int, db: Session = Depends(get_db)):
    """
    Get all transcriptions for a specific call log
    """
    # Verify call log exists
    db_call_log = crud.get_call_log(db, call_log_id=call_log_id)
    if db_call_log is None:
        raise HTTPException(status_code=404, detail="Call log not found")
    
    transcriptions = crud.get_transcriptions_for_call(db, call_log_id=call_log_id)
    return transcriptions

@app.get("/call-logs/stats/summary")
async def get_call_stats_summary(db: Session = Depends(get_db)):
    """
    Get summary statistics for call logs
    """
    total_calls = db.query(models.CallLog).count()
    successful_transcriptions = db.query(models.Transcription).filter(
        models.Transcription.status == "success"
    ).count()
    
    # Get call status distribution
    status_distribution = db.query(
        models.CallLog.status,
        db.func.count(models.CallLog.id)
    ).group_by(models.CallLog.status).all()
    
    return {
        "total_calls": total_calls,
        "successful_transcriptions": successful_transcriptions,
        "status_distribution": dict(status_distribution),
        "last_updated": datetime.utcnow().isoformat()
    }

# Add startup event to test connection (without creating tables)
@app.on_event("startup")
async def startup_event():
    print("Testing database connection...")
    if test_connection():
        print("Database connection successful!")
    if check_tables_exist():
        print("Required tables found!")
    else:
        print("Warning: Some tables might be missing")

# This allows running with python app/main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)