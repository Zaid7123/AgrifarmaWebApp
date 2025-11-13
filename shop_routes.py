from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Product

shop_bp = Blueprint('shop', __name__, url_prefix='/shop')

@shop_bp.route('/')
def marketplace():
    """View all products"""
    page = request.args.get('page', 1, type=int)
    category = request.args.get('category', '')
    
    query = Product.query
    if category:
        query = query.filter_by(category=category)
    
    products = query.order_by(Product.date_posted.desc()).paginate(page=page, per_page=12)
    categories = db.session.query(Product.category).distinct() if Product.query.first() else []
    
    return render_template('marketplace.html', products=products, categories=categories, active_category=category)

@shop_bp.route('/product/<int:product_id>')
def view_product(product_id):
    """View a single product"""
    product = Product.query.get_or_404(product_id)
    return render_template('product_detail.html', product=product)

@shop_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_product():
    """Add a new product"""
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        price = request.form.get('price')
        category = request.form.get('category')
        stock = request.form.get('stock', 0)
        
        if not all([title, description, price, category]):
            flash('All fields are required!', 'danger')
            return redirect(url_for('shop.add_product'))
        
        try:
            product = Product(
                title=title,
                description=description,
                price=float(price),
                category=category,
                stock=int(stock),
                seller_id=current_user.id
            )
            db.session.add(product)
            db.session.commit()
            flash('Product added successfully!', 'success')
            return redirect(url_for('shop.view_product', product_id=product.id))
        except Exception as e:
            flash(f'Error adding product: {str(e)}', 'danger')
    
    return render_template('add_product.html')
