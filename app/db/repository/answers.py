from sqlalchemy.orm import Session
from app.db.models.answer import Answer
from app.schemas.answer import AnswerCreate


def get_answer(db: Session, answer_id: int):
    return db.query(Answer).filter(Answer.id == answer_id).first()


def create_answer_for_question(db: Session, answer: AnswerCreate, question_id: int):
    db_answer = Answer(**answer.model_dump(), question_id=question_id)
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def delete_answer(db: Session, answer_id: int):
    db_answer = db.query(Answer).filter(Answer.id == answer_id).first()
    if db_answer:
        db.delete(db_answer)
        db.commit()
    return db_answer
