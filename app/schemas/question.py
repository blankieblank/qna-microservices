from pydantic import BaseModel, Field
from datetime import datetime
from typing import List
from .answer import Answer


class QuestionBase(BaseModel):
    text: str = Field(..., min_length=5, max_length=500)


class QuestionCreate(QuestionBase):
    pass


class Question(QuestionBase):
    id: int
    created_at: datetime
    answers: List["Answer"] = []

    class Config:
        from_attributes = True


Question.model_rebuild()
