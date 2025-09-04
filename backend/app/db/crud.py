from sqlalchemy.orm import Session
from app.db import models
from app.schemas import call

def get_call_logs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.CallLog).offset(skip).limit(limit).all()

def get_call_log(db: Session, call_log_id: int):
    return db.query(models.CallLog).filter(models.CallLog.id == call_log_id).first()

def get_transcriptions_for_call(db: Session, call_log_id: int):
    return db.query(models.Transcription).filter(models.Transcription.call_log_id == call_log_id).all()

def create_call_log(db: Session, call_log: call.CallLogCreate):
    db_call_log = models.CallLog(**call_log.model_dump())
    db.add(db_call_log)
    db.commit()
    db.refresh(db_call_log)
    return db_call_log

def create_transcription(db: Session, transcription: call.TranscriptionCreate):
    db_transcription = models.Transcription(**transcription.model_dump())
    db.add(db_transcription)
    db.commit()
    db.refresh(db_transcription)
    return db_transcription