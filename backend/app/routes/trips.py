from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import SavedTrip, User
from app.schemas import TripIn
from app.security import current_user

router = APIRouter(prefix="/trips", tags=["saved trips"])

@router.get("")
def list_trips(db: Session = Depends(get_db), user: User = Depends(current_user)):
    rows = db.query(SavedTrip).filter(SavedTrip.user_id == user.id).order_by(SavedTrip.created_at.desc()).all()
    return [{"id":x.id,"origin":x.origin,"destination":x.destination,
             "travel_date":x.travel_date,"category":x.category} for x in rows]

@router.post("")
def save_trip(data: TripIn, db: Session = Depends(get_db), user: User = Depends(current_user)):
    if data.origin.strip().casefold() == data.destination.strip().casefold():
        raise HTTPException(400, "Origin and destination must be different")
    trip = SavedTrip(user_id=user.id, origin=data.origin.strip(),
                     destination=data.destination.strip(), travel_date=data.travel_date,
                     category=data.category)
    db.add(trip); db.commit(); db.refresh(trip)
    return {"id":trip.id,"message":"Trip saved"}

@router.delete("/{trip_id}")
def delete_trip(trip_id: int, db: Session = Depends(get_db), user: User = Depends(current_user)):
    trip = db.query(SavedTrip).filter(SavedTrip.id == trip_id, SavedTrip.user_id == user.id).first()
    if not trip: raise HTTPException(404, "Trip not found")
    db.delete(trip); db.commit()
    return {"message":"Trip deleted"}
