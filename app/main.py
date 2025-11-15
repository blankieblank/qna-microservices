from fastapi import FastAPI
from starlette.exceptions import ExceptionMiddleware
from app.api.endpoints import questions, answers
from app.core.exception_handlers import unhandled_exception_handler

app = FastAPI(title="QnA Service")

app.add_middleware(ExceptionMiddleware, handlers={
    Exception: unhandled_exception_handler
})

app.include_router(questions.router, prefix="/questions", tags=["Questions"])
app.include_router(answers.router, prefix="/answers", tags=["Answers"])
app.include_router(answers.questions_router) 


@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Welcome to the QnA API!"}
