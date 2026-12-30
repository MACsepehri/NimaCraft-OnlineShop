from flask import Blueprint,session,redirect,render_template,request,flash,current_app
from config import db,User,Product
import os,random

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

@dashboard_bp.route('/create')
def create_new_product():
    return render_template('dashboard/create.html')

@dashboard_bp.route('/create/complete', methods=['POST'])
def complete_creating_new_product():
    name = request.form.get('product_name','')
    price = request.form.get('product_price','')
    desc = request.form.get('product_desc','')
    cover = request.files.get('cover')
    filename = random.randint(1111111111,9999999999)
    save_dir = os.path.join(current_app.static_folder, 'image', 'products')
    os.makedirs(save_dir, exist_ok=True)
    cover.save(os.path.join(save_dir, f'{filename}.png'))

    product = Product(name=name,price=price,desc=desc,cover_file_path=f'/static/image/products/{filename}.png')
    db.session.add(product)
    db.session.commit()

    flash('با موفقیت محصول اضافه شد.')

    return redirect('/')

@dashboard_bp.route('/cart')
def cart():
    pass

@dashboard_bp.route('/add-product')
def add_product():
    pass