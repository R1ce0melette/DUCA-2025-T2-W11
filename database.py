from app import app, db, User, Product
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

with app.app_context():
    db.drop_all()
    db.create_all()

    admin_password = "supersecretpassword_for_admin_123"
    hashed_admin_password = hash_password(admin_password)
    admin = User(user_name='admin', password=hashed_admin_password, note='ducactf{4_way_70_be_loved_mor3}')
    db.session.add(admin)

    products_data = [
        {'name': 'Apple', 'unit_price': 0.5, 'description': 'A crisp, sweet apple.'},
        {'name': 'Banana', 'unit_price': 0.3, 'description': 'A ripe, yellow banana.'},
        {'name': 'Orange', 'unit_price': 0.6, 'description': 'A juicy, citrus orange.'},
        {'name': 'Milk', 'unit_price': 2.5, 'description': 'A carton of fresh milk.'},
        {'name': 'Bread', 'unit_price': 1.8, 'description': 'A loaf of whole wheat bread.'},
        {'name': 'Cheese', 'unit_price': 4.0, 'description': 'A block of cheddar cheese.'},
        {'name': 'Flag', 'unit_price': 999.99, 'description': 'A very expensive flag.'}
    ]

    for p_data in products_data:
        product = Product(**p_data)
        db.session.add(product)

    db.session.commit()

    print("Database initialized with sample data.")
    print(f"Admin password: {admin_password}")
