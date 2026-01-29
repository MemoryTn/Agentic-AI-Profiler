"""Pydantic Schemas"""
from typing import List, Optional, Literal
from pydantic import BaseModel, Field

class StudentProfileSchema(BaseModel):
    full_name: str
    student_id: Optional[str] = Field(None, description="Student ID")
    email: Optional[str] = None
    phone: Optional[str] = None
    location: Optional[str] = Field(None, description="City, Country in English")
    gpa: Optional[float] = Field(None, description="GPA as float")
    hard_skills: List[str] = Field(default_factory=list, description="HARD / technical skills only")
    soft_skills: List[str] = Field(default_factory=list, description="Soft skills / personality")
    interests: List[str] = Field(default_factory=list, description="Hobbies or personal interests")
    hidden_skills: List[str] = Field(
        default_factory=list,
        description="Inferred competencies from projects/experience (KR2)"
    )

class ToolDecision(BaseModel):
    selected_tool: Literal["speed", "vision", "hybrid"] = Field(
        description="Tool selection: 'speed' for text layer, 'vision' for OCR, 'hybrid' for both"
    )
    reasoning: str = Field(description="Explain why this tool was chosen")
    estimated_time: float = Field(description="Expected processing time in seconds")
    confidence: float = Field(description="Confidence score 0-1")
