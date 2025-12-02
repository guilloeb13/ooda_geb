"""
Schemas de Pydantic para validación de datos API
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime


class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str = "1.0.0"
    ollama_available: bool = False


class ContextRequest(BaseModel):
    sector: Optional[str] = "Aviation"
    operation_type: Optional[str] = "General"
    priorities: Optional[List[str]] = None
    model: Optional[str] = "llama3"
    dry_run: Optional[bool] = False
    num_coas: Optional[int] = 3


class LoopResponse(BaseModel):
    loop_id: str
    status: str
    duration_seconds: float
    summary: Dict[str, Any]
    message: str


class PhaseResponse(BaseModel):
    phase: str
    timestamp: str
    status: str
    summary: Optional[Dict[str, Any]] = None
    data: Optional[Dict[str, Any]] = None


class ReportResponse(BaseModel):
    report_type: str
    loop_id: Optional[str] = None
    generated_at: str
    data: Dict[str, Any]
