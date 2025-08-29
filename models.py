from sqlalchemy import Column, Integer, String, Float, ForeignKey, UniqueConstraint
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, index=True, nullable=False)
    last_name = Column(String, index=True, nullable=True)
    department = Column(String, index=True, nullable=True)

    scores = relationship("Score", back_populates="student", cascade="all, delete-orphan")

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete='CASCADE'), nullable=False)
    subject = Column(String, nullable=False)
    score = Column(Float, nullable=False)

    student = relationship("Student", back_populates="scores")
    __table_args__ = (UniqueConstraint('student_id','subject', name='uix_student_subject'),)
