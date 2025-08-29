from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import crud, schemas
from database import get_db

router = APIRouter()

@router.post("/{student_id}/scores/", response_model=schemas.ScoreOut, status_code=status.HTTP_201_CREATED)
def add_update_score(student_id: int, score_in: schemas.ScoreCreate, db: Session = Depends(get_db)):
    res, action = crud.add_or_update_score(db, student_id, score_in)
    if res is None and action == "student-not-found":
        raise HTTPException(status_code=404, detail="Student not found")
    return res

@router.get("/{student_id}/average-score/")
def student_average(student_id: int, db: Session = Depends(get_db)):
    avg = crud.get_student_average(db, student_id)
    if avg is None:
        raise HTTPException(status_code=404, detail="No scores found or student not found")
    return {"student_id": student_id, "average_score": round(float(avg), 2)}

@router.get("/top-scorer/{subject}")
def top_scorer(subject: str, db: Session = Depends(get_db)):
    res = crud.top_scorer_in_subject(db, subject)
    if not res:
        raise HTTPException(status_code=404, detail="No scores for subject")
    student = res['student']
    score = res['score']
    name = f"{student.first_name} {student.last_name}".strip()
    return {"student_id": student.id, "student_name": name, "score": score.score}
