from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(200), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    is_admin = db.Column(db.Boolean, nullable=False, default=False)
    in_cart_products = db.Column(db.JSON, nullable=False, default=list)
    bought_products = db.Column(db.JSON, nullable=False, default=list)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(200), nullable=False)
    price = db.Column(db.String(200), nullable=False)
    cover_file_path = db.Column(db.String(200), nullable=False)