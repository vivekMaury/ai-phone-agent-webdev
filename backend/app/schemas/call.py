from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List

class TranscriptionBase(BaseModel):
    text: str
    confidence: float
    audio_format: str
    duration: float
    language: str
    status: str
    error_message: Optional[str] = None

class TranscriptionCreate(TranscriptionBase):
    call_log_id: int

class Transcription(TranscriptionBase):
    id: int
    call_log_id: int
    created_at: datetime

    # Pydantic V2 configuration
    model_config = ConfigDict(from_attributes=True)

class CallLogBase(BaseModel):
    caller: str
    callee: str
    status: str
    recording_url: Optional[str] = None
    timestamp: datetime

class CallLogCreate(CallLogBase):
    pass

class CallLog(CallLogBase):
    id: int
    timestamp: datetime
    transcriptions: List[Transcription] = []

    # Pydantic V2 configuration
    model_config = ConfigDict(from_attributes=True)