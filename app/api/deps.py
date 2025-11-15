import logging
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status
from app.db.session import SessionLocal

logger = logging.getLogger(__name__)

def get_db():
    db = SessionLocal()
    try:
        yield db
    except SQLAlchemyError as e:
        logger.error(f"Database error occurred: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service is temporarily unavailable due to a database error."
        )
    finally:
        db.close()
