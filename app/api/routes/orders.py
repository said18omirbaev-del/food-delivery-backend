from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.order import Order, OrderItem, OrderStatus
from app.models.menu_item import MenuItem
from app.models.user import User, UserRole
from app.schemas.order import OrderCreate, OrderOut
from app.api.deps import get_current_user, require_role

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=OrderOut)
def create_order(data: OrderCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    total = 0
    items_data = []
    for item in data.items:
        menu_item = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        if not menu_item:
            raise HTTPException(status_code=404, detail=f"Menu item {item.menu_item_id} not found")
        total += menu_item.price * item.quantity
        items_data.append((menu_item, item.quantity))

    order = Order(
        client_id=current_user.id,
        restaurant_id=data.restaurant_id,
        total_price=total,
        delivery_address=data.delivery_address,
        delivery_lat=data.delivery_lat,
        delivery_lng=data.delivery_lng,
    )
    db.add(order)
    db.commit()
    db.refresh(order)

    for menu_item, quantity in items_data:
        order_item = OrderItem(
            order_id=order.id,
            menu_item_id=menu_item.id,
            quantity=quantity,
            price=menu_item.price
        )
        db.add(order_item)
    db.commit()
    db.refresh(order)
    return order

@router.get("/my", response_model=List[OrderOut])
def my_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Order).filter(Order.client_id == current_user.id).all()

@router.get("/restaurant", response_model=List[OrderOut])
def restaurant_orders(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.restaurant))):
    from app.models.restaurant import Restaurant
    restaurant = db.query(Restaurant).filter(Restaurant.user_id == current_user.id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return db.query(Order).filter(Order.restaurant_id == restaurant.id).all()

@router.get("/courier", response_model=List[OrderOut])
def courier_orders(db: Session = Depends(get_db), current_user: User = Depends(require_role(UserRole.courier))):
    return db.query(Order).filter(Order.status == OrderStatus.ready).all()

@router.put("/{order_id}/status")
def update_status(order_id: int, status: OrderStatus, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if current_user.role == UserRole.courier and order.status == OrderStatus.ready:
        order.courier_id = current_user.id
    order.status = status
    db.commit()
    db.refresh(order)
    return order

@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order