from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, DateTime, Text, Float
from sqlalchemy.orm import relationship
from app.db.database import Base
import datetime

class CallLog(Base):
    """Base call log model for storing call information"""
    __tablename__ = "call_logs"

    id = Column(Integer, primary_key=True, index=True)
    caller = Column(String(50))
    callee = Column(String(50))
    status = Column(String(20))
    recording_url = Column(String(500), nullable=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    # Relationship with transcriptions
    transcriptions = relationship("Transcription", back_populates="call_log")

class Transcription(Base):
    """Model for storing speech-to-text transcriptions"""
    __tablename__ = "transcriptions"

    id = Column(Integer, primary_key=True, index=True)
    call_log_id = Column(Integer, ForeignKey('call_logs.id'))
    text = Column(Text)  # The transcribed text
    confidence = Column(Float)  # Confidence score from Google STT
    audio_format = Column(String(50))  # Format of the processed audio
    duration = Column(Float)  # Duration of the audio in seconds
    language = Column(String(10))  # Language code used for transcription
    status = Column(String(20))  # Status of transcription (success/error)
    error_message = Column(Text, nullable=True)  # Store any error messages
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    # Relationship with call_log
    call_log = relationship("CallLog", back_populates="transcriptions")

# If you have a User table for authentication, add it here
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)