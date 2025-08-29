from sqlalchemy.orm import Session
import models, schemas
from sqlalchemy import func

def create_student(db: Session, student: schemas.StudentCreate):
    db_student = models.Student(first_name=student.first_name, last_name=student.last_name, department=student.department)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def list_students(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Student).offset(skip).limit(limit).all()

def delete_student(db: Session, student_id: int):
    s = get_student(db, student_id)
    if s:
        db.delete(s)
        db.commit()
        return True
    return False

def search_students(db: Session, name: str):
    q = f"%{name}%"
    return db.query(models.Student).filter((models.Student.first_name.ilike(q)) | (models.Student.last_name.ilike(q))).all()

def add_or_update_score(db: Session, student_id: int, score_in: schemas.ScoreCreate):
    student = get_student(db, student_id)
    if not student:
        return None, "student-not-found"
    existing = db.query(models.Score).filter(models.Score.student_id==student_id, models.Score.subject==score_in.subject).first()
    if existing:
        existing.score = score_in.score
        db.add(existing)
        db.commit()
        db.refresh(existing)
        return existing, "updated"
    new = models.Score(student_id=student_id, subject=score_in.subject, score=score_in.score)
    db.add(new)
    db.commit()
    db.refresh(new)
    return new, "created"

def get_student_average(db: Session, student_id: int):
    avg = db.query(func.avg(models.Score.score)).filter(models.Score.student_id==student_id).scalar()
    return avg

def top_scorer_in_subject(db: Session, subject: str):
    top = db.query(models.Score).filter(models.Score.subject==subject).order_by(models.Score.score.desc()).first()
    if not top:
        return None
    student = db.query(models.Student).filter(models.Student.id==top.student_id).first()
    return {"student": student, "score": top}

def department_average(db: Session, department: str):
    avg = db.query(func.avg(models.Score.score)).join(models.Student, models.Score.student_id==models.Student.id).filter(models.Student.department==department).scalar()
    return avg
