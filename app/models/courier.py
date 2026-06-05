from sqlalchemy import Column, Integer, Float, Boolean, ForeignKey, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class Courier(Base):
    __tablename__ = "couriers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    phone = Column(String)
    vehicle_type = Column(String, default="bike")
    is_available = Column(Boolean, default=True)
    current_lat = Column(Float)
    current_lng = Column(Float)

    user = relationship("User")
