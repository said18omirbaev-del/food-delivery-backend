from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(String)
    address = Column(String)
    phone = Column(String)
    image_url = Column(String)
    cuisine = Column(String)
    rating = Column(Float, default=0.0)
    is_active = Column(Boolean, default=True)
    latitude = Column(Float)
    longitude = Column(Float)

    menu_items = relationship("MenuItem", back_populates="restaurant")
    orders = relationship("Order", back_populates="restaurant")
