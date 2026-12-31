from flask import Flask,render_template,redirect,session,request
from config import db,Product
from dotenv import load_dotenv
from bp import dashboard_bp
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ['SECRET_KEY']
app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{os.environ['DB_USERNAME']}:{os.environ['DB_PASSWORD']}@{os.environ['DB_HOST']}/{os.environ['DB_NAME']}"
db.init_app(app)

with app.app_context():
    db.drop_all()
    db.create_all()

@app.route('/')
def index():
    products = Product.query.all()
    print(products)
    return render_template('index.html',product=products)

if __name__ == '__main__':
    app.run(debug=True)