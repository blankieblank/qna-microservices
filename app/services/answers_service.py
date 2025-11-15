from sqlalchemy.orm import Session
from app.db.repository import questions as questions_repo, answers as answers_repo
from app.schemas.answer import AnswerCreate
from fastapi import HTTPException, status

def add_answer_to_question(db: Session, question_id: int, answer: AnswerCreate):
    question = questions_repo.get_question(db, question_id)
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question with id {question_id} not found"
        )
    return answers_repo.create_answer_for_question(db=db, answer=answer, question_id=question_id)


def get_answer_by_id(db: Session, answer_id: int):
    return answers_repo.get_answer(db=db, answer_id=answer_id)


def remove_answer(db: Session, answer_id: int):
    return answers_repo.delete_answer(db=db, answer_id=answer_id)
