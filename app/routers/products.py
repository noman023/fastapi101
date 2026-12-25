from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.dbconfig import get_db

router = APIRouter(
    prefix="/api/products",
    tags=["products"]
)

@router.get("/test-db")
def test_db(db: Session = Depends(get_db)):
    return {"message": "Database session created successfully"}