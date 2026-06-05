from pydantic import BaseModel
from typing import Optional

class CourierUpdate(BaseModel):
    is_available: Optional[bool] = None
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None
    vehicle_type: Optional[str] = None

class CourierOut(BaseModel):
    id: int
    user_id: int
    phone: Optional[str] = None
    vehicle_type: str
    is_available: bool
    current_lat: Optional[float] = None
    current_lng: Optional[float] = None

    class Config:
        from_attributes = True