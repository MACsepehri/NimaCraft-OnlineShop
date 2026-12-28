from flask import Blueprint,session,redirect,render_template,request,flash
from config import db,User
import os

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def dashboard_index_page():
    if not session:
        return redirect('/dashboard/login')
    user = session.get('user', {})
    bought_products = user.get('bought_products', []) or []
    in_cart_products = user.get('in_cart_products', []) or []
    total_boughts = len(bought_products)
    bought_kinds = {}
    for product in bought_products:
        product_name = product.get('name', 'نامشخص') if isinstance(product, dict) else str(product)
        bought_kinds[product_name] = bought_kinds.get(product_name, 0) + 1
    return render_template('dashboard/index.html',
                           user=user,
                           total_boughts=total_boughts,
                           bought_kinds=bought_kinds,
                           in_cart_count=len(in_cart_products))

@dashboard_bp.route('/login')
def login():
    if session:
        return redirect('/dashboard')
    return render_template('dashboard/login.html')

@dashboard_bp.route('/login/complete',methods=['POST'])
def login_complete():
    username = request.form.get('username','')
    password = request.form.get('password','')
    if username=='' or password=='':
        flash('نام کاربری یا رمز عبور نباید خالی باشد.','error')
        return redirect('/dashboard/login')
    is_exist = User.query.filter_by(username=username,password=password).first()
    if is_exist:
        session['user'] = {'username':is_exist.username,'password':is_exist.password,'is_admin':is_exist.is_admin,'in_cart_products':is_exist.in_cart_products,'bought_products':is_exist.bought_products}
        flash('خوش برگشتید!','success')
        return redirect('/dashboard')
    is_admin = 0
    if username == os.environ['ADMIN_USERNAME'] and password == os.environ['ADMIN_PASSWORD']:
        is_admin = 1
    user = User(username=username,password=password,is_admin=is_admin)
    db.session.add(user)
    db.session.commit()
    session['user'] = {'username':user.username,'password':user.password,'is_admin':user.is_admin,'in_cart_products':user.in_cart_products,'bought_products':user.bought_products}
    flash('با موفقیت حساب کاربری ساختید!','success')
    return redirect('/dashboard')

@dashboard_bp.route('/cart')
def cart():
    pass

@dashboard_bp.route('/add-product')
def add_product():
    pass