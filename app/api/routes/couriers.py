from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.courier import Courier
from app.models.user import User, UserRole
from app.schemas.courier import CourierOut, CourierUpdate
from app.api.deps import get_current_user, require_role

router = APIRouter(prefix="/couriers", tags=["couriers"])

@router.get("/me", response_model=CourierOut)
def get_my_profile(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.courier))):
    courier = db.query(Courier).filter(Courier.user_id == current_user.id).first()
    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")
    return courier

@router.put("/me", response_model=CourierOut)
def update_profile(data: CourierUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.courier))):
    courier = db.query(Courier).filter(Courier.user_id == current_user.id).first()
    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")
    for key, value in data.model_dump(exclude_none=True).items():
        setattr(courier, key, value)
    db.commit()
    db.refresh(courier)
    return courier

@router.get("/", response_model=List[CourierOut])
def get_all_couriers(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.admin))):
    return db.query(Courier).all()

@router.get("/{courier_id}/location")
def get_courier_location(courier_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    courier = db.query(Courier).filter(Courier.id == courier_id).first()
    if not courier:
        raise HTTPException(status_code=404, detail="Courier not found")
    return {"lat": courier.current_lat, "lng": courier.current_lng}