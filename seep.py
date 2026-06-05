from app.core.database import SessionLocal
from app.core.security import get_password_hash
from app.models.user import User, UserRole
from app.models.restaurant import Restaurant
from app.models.menu_item import MenuItem
from app.models.courier import Courier

db = SessionLocal()

admin = User(name="Admin", email="admin@food.com", hashed_password=get_password_hash("admin123"), role=UserRole.admin)
db.add(admin)

rest_user = User(name="Ресторан Самарканд", email="samarkand@food.com", hashed_password=get_password_hash("rest123"), role=UserRole.restaurant)
db.add(rest_user)
db.commit()

restaurant = Restaurant(user_id=rest_user.id, name="Самарканд", description="Узбекская кухня", address="ул. Навои 15, Ташкент", cuisine="Узбекская", rating=4.8, latitude=41.2995, longitude=69.2401)
db.add(restaurant)
db.commit()

items = [
    MenuItem(restaurant_id=restaurant.id, name="Плов", description="Классический узбекский плов", price=35000, category="Основное"),
    MenuItem(restaurant_id=restaurant.id, name="Шашлык", description="Шашлык из баранины", price=45000, category="Основное"),
    MenuItem(restaurant_id=restaurant.id, name="Лагман", description="Суп с домашней лапшой", price=28000, category="Супы"),
    MenuItem(restaurant_id=restaurant.id, name="Самса", description="Выпечка с мясом", price=8000, category="Закуски"),
    MenuItem(restaurant_id=restaurant.id, name="Чайник чая", description="Зелёный чай", price=5000, category="Напитки"),
]
db.add_all(items)

courier_user = User(name="Курьер Алишер", email="courier@food.com", hashed_password=get_password_hash("courier123"), role=UserRole.courier)
db.add(courier_user)
db.commit()

courier = Courier(user_id=courier_user.id, phone="+998901234567", vehicle_type="bike", is_available=True)
db.add(courier)
db.commit()

print("✅ Seed данные добавлены!")
db.close()