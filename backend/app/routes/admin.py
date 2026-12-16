from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, SavedTrip
from app.security import admin_user

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/stats")
def stats(db: Session = Depends(get_db), user: User = Depends(admin_user)):
    return {"users": db.query(User).count(), "saved_trips": db.query(SavedTrip).count()}
