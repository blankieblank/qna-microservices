from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas.question import Question, QuestionCreate
from app.services import questions_service

router = APIRouter()


@router.post("/", response_model=Question, status_code=status.HTTP_201_CREATED)
def create_question(question: QuestionCreate, db: Session = Depends(deps.get_db)):
    return questions_service.create_new_question(db=db, question=question)


@router.get("/", response_model=List[Question])
def list_questions(db: Session = Depends(deps.get_db)):
    return questions_service.get_all_questions(db=db)


@router.get("/{question_id}", response_model=Question)
def read_question(question_id: int, db: Session = Depends(deps.get_db)):
    db_question = questions_service.get_question_by_id(db, question_id=question_id)
    if not db_question:
        raise HTTPException(status_code=404, detail="Question not found")
    return db_question


@router.delete("/{question_id}", response_model=Question)
def delete_question(
    question_id: int,
    db: Session = Depends(deps.get_db)
):
    deleted_question = questions_service.remove_question(db, question_id=question_id)
    if not deleted_question:
        raise HTTPException(status_code=404, detail="Question not found")
    return deleted_question
