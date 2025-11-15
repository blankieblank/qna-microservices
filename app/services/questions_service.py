from sqlalchemy.orm import Session
from app.db.repository import questions as questions_repo
from app.schemas.question import QuestionCreate


def create_new_question(db: Session, question: QuestionCreate):
    return questions_repo.create_question(db=db, question=question)


def get_all_questions(db: Session):
    return questions_repo.get_all_questions(db=db)


def get_question_by_id(db: Session, question_id: int):
    return questions_repo.get_question(db=db, question_id=question_id)


def remove_question(db: Session, question_id: int):
    return questions_repo.delete_question(db=db, question_id=question_id)
