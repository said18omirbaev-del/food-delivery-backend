from pydantic import BaseModel
from typing import Optional

class RestaurantCreate(BaseModel):
    name: str
    description: Optional[str] = None
    address: str
    phone: Optional[str] = None
    image_url: Optional[str] = None
    cuisine: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None

class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    image_url: Optional[str] = None
    cuisine: Optional[str] = None
    is_active: Optional[bool] = None

class MenuItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    category: Optional[str] = None

class MenuItemOut(BaseModel):
    id: int
    restaurant_id: int
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    category: Optional[str] = None
    is_available: bool

    class Config:
        from_attributes = True

class RestaurantOut(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    address: str
    phone: Optional[str] = None
    image_url: Optional[str] = None
    cuisine: Optional[str] = None
    rating: float
    is_active: bool
    latitude: Optional[float] = None
    longitude: Optional[float] = None

    class Config:
        from_attributes = True
        