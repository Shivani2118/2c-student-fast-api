from pydantic import BaseModel, Field, confloat
from typing import Optional, List

class ScoreCreate(BaseModel):
    subject: str = Field(..., min_length=1)
    score: confloat(ge=0, le=100)

class ScoreOut(BaseModel):
    id: int
    student_id: int
    subject: str
    score: float
    class Config:
        orm_mode = True

class StudentBase(BaseModel):
    first_name: str = Field(..., min_length=1)
    last_name: Optional[str] = None
    department: Optional[str] = None

class StudentCreate(StudentBase):
    pass

class StudentOut(StudentBase):
    id: int
    scores: List[ScoreOut] = []
    class Config:
        orm_mode = True
