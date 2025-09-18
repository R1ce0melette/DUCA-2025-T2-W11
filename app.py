from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
import hashlib
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Models ---
class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    note = db.Column(db.Text, nullable=True)

class Product(db.Model):
    __tablename__ = 'products'
    product_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    unit_price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text, nullable=True)

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# --- Routes ---
@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    products = Product.query.all()
    return render_template('index.html', products=products)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        hashed_password = hash_password(password)
        
        user = User.query.filter_by(user_name=username, password=hashed_password).first()
        
        if user:
            session['user_id'] = user.user_id
            session['username'] = user.user_name
            return redirect(url_for('index'))
        else:
            flash('Invalid credentials')
            return redirect(url_for('login'))
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if User.query.filter_by(user_name=username).first():
            flash('Username already exists')
            return redirect(url_for('register'))

        hashed_password = hash_password(password)
        new_user = User(user_name=username, password=hashed_password, note='')
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
        
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/search')
def search():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    query = request.args.get('query', '')
    
    # Simple filter to make it a bit harder
    if 'union' in query.lower() or 'select' in query.lower():
        flash("Nice try!")
        return render_template('index.html', products=[])

    # Vulnerable part
    from sqlalchemy import text
    result = db.session.execute(text(f"SELECT * FROM products WHERE name LIKE '%{query}%'")).fetchall()

    # Process results into a dictionary to avoid template errors with mismatched columns
    products = []
    for row in result:
        products.append({
            'name': row[1],  # Corresponds to name/user_name
            'description': row[3], # Corresponds to description/note
            'unit_price': row[2] # Corresponds to unit_price/password
        })

    return render_template('index.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)
