from flask import Blueprint

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def dashboard_index_page():
    pass

@dashboard_bp.route('/login')
def login():
    pass

@dashboard_bp.route('/cart')
def cart():
    pass

@dashboard_bp.route('/add-product')
def add_product():
    pass