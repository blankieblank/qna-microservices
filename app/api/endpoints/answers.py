from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api import deps
from app.schemas.answer import Answer, AnswerCreate
from app.services import answers_service

router = APIRouter()

questions_router = APIRouter()


@questions_router.post("/questions/{question_id}/answers/", response_model=Answer, tags=["Answers"])
def create_answer_for_question(question_id: int, answer: AnswerCreate, db: Session = Depends(deps.get_db)):
    return answers_service.add_answer_to_question(db=db, question_id=question_id, answer=answer)


@router.get("/{answer_id}", response_model=Answer)
def read_answer(answer_id: int, db: Session = Depends(deps.get_db)):
    db_answer = answers_service.get_answer_by_id(db, answer_id=answer_id)
    if not db_answer:
        raise HTTPException(status_code=404, detail="Answer not found")
    return db_answer


@router.delete("/{answer_id}", response_model=Answer)
def delete_answer(answer_id: int, db: Session = Depends(deps.get_db)):
    deleted_answer = answers_service.remove_answer(db, answer_id=answer_id)
    if not deleted_answer:
        raise HTTPException(status_code=404, detail="Answer not found")
    return deleted_answer
