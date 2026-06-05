from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User, UserRole
from app.models.order import Order
from app.models.restaurant import Restaurant
from app.models.courier import Courier
from app.api.deps import require_role

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/stats")
def get_stats(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.admin))):
    total_users = db.query(User).count()
    total_orders = db.query(Order).count()
    total_restaurants = db.query(Restaurant).count()
    total_couriers = db.query(Courier).count()
    total_revenue = db.query(Order).with_entities(
        db.query(Order).with_entities(__import__('sqlalchemy').func.sum(Order.total_price)).scalar()
    ).scalar() or 0

    return {
        "total_users": total_users,
        "total_orders": total_orders,
        "total_restaurants": total_restaurants,
        "total_couriers": total_couriers,
        "total_revenue": total_revenue
    }

@router.get("/users")
def get_users(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.admin))):
    return db.query(User).all()

@router.get("/orders")
def get_orders(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.admin))):
    return db.query(Order).all()