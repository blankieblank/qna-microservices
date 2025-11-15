from sqlalchemy.orm import declarative_base

Base = declarative_base()

from .question import Question
from .answer import Answer
