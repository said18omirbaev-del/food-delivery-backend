from pydantic import BaseModel
from typing import Optional, List
from app.models.order import OrderStatus
from datetime import datetime

class OrderItemCreate(BaseModel):
    menu_item_id: int
    quantity: int

class OrderCreate(BaseModel):
    restaurant_id: int
    items: List[OrderItemCreate]
    delivery_address: str
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None

class OrderItemOut(BaseModel):
    id: int
    menu_item_id: int
    quantity: int
    price: float

    class Config:
        from_attributes = True

class OrderOut(BaseModel):
    id: int
    client_id: int
    restaurant_id: int
    courier_id: Optional[int] = None
    status: OrderStatus
    total_price: float
    delivery_address: str
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None
    created_at: datetime
    items: List[OrderItemOut] = []

    class Config:
        from_attributes = True