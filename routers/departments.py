from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
from database import get_db

router = APIRouter()

@router.get("/{department}/average-score/")
def department_average(department: str, db: Session = Depends(get_db)):
    avg = crud.department_average(db, department)
    if avg is None:
        raise HTTPException(status_code=404, detail="No scores found for department")
    return {"department": department, "average_score": round(float(avg), 2)}
