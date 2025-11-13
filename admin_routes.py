from flask import Blueprint, render_template
from flask_login import login_required, current_user

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
@login_required
def dashboard():
    """Admin dashboard"""
    if not current_user.is_admin:
        return render_template('403.html'), 403
    return render_template('admin_dashboard.html')
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from models import db, Product, Consultant, User
from sqlalchemy import func
import os
from werkzeug.utils import secure_filename

# Upload settings
UPLOAD_RELATIVE_DIR = os.path.join('static', 'images', 'uploads')
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
UPLOAD_DIR = os.path.join(PROJECT_ROOT, UPLOAD_RELATIVE_DIR)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_image_file(file_storage):
    """Save uploaded FileStorage to the uploads directory and return the static URL path."""
    if not file_storage or file_storage.filename == '':
        return None
    if not allowed_file(file_storage.filename):
        return None
    # Ensure upload directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    filename = secure_filename(file_storage.filename)
    # Avoid filename collisions by prefixing with timestamp
    import time
    filename = f"{int(time.time())}_{filename}"
    dest_path = os.path.join(UPLOAD_DIR, filename)
    file_storage.save(dest_path)
    # Return URL path used by templates
    return '/' + os.path.join(UPLOAD_RELATIVE_DIR.replace('\\', '/'), filename)

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

def admin_required(f):
    """Decorator to check if user is admin"""
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Access denied. Admin privileges required.', 'danger')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/')
@login_required
@admin_required
def dashboard():
    """Admin dashboard with statistics"""
    total_users = User.query.count()
    total_products = Product.query.count()
    total_consultants = Consultant.query.count()
    recent_products = Product.query.order_by(Product.date_posted.desc()).limit(5).all()
    
    return render_template('admin_dashboard.html',
                         total_users=total_users,
                         total_products=total_products,
                         total_consultants=total_consultants,
                         recent_products=recent_products)

# ==================== PRODUCTS MANAGEMENT ====================

@admin_bp.route('/products')
@login_required
@admin_required
def manage_products():
    """List all products for management"""
    page = request.args.get('page', 1, type=int)
    products = Product.query.paginate(page=page, per_page=10)
    return render_template('admin_products.html', products=products)

@admin_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_product():
    """Add a new product"""
    if request.method == 'POST':
        try:
            # Handle uploaded image file first (takes precedence over URL)
            image_url = request.form.get('image_url')
            image_file = request.files.get('image_file')
            saved_path = None
            if image_file and image_file.filename:
                saved_path = save_image_file(image_file)
            if saved_path:
                image_url = saved_path

            product = Product(
                title=request.form.get('title'),
                description=request.form.get('description'),
                price=float(request.form.get('price', 0)),
                category=request.form.get('category'),
                image_url=image_url,
                location=request.form.get('location'),
                stock=int(request.form.get('stock', 0)),
                seller_id=current_user.id
            )
            db.session.add(product)
            db.session.commit()
            flash(f'Product "{product.title}" added successfully!', 'success')
            return redirect(url_for('admin.manage_products'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding product: {str(e)}', 'danger')
    
    categories = ['Vegetables', 'Fruits', 'Grains', 'Seeds', 'Tools', 'Fertilizers', 'Equipment', 'Other']
    return render_template('admin_add_product.html', categories=categories)

@admin_bp.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_product(product_id):
    """Edit a product"""
    product = Product.query.get_or_404(product_id)
    
    if request.method == 'POST':
        try:
            product.title = request.form.get('title')
            product.description = request.form.get('description')
            product.price = float(request.form.get('price', 0))
            product.category = request.form.get('category')
            # Handle uploaded file (takes precedence over URL)
            image_url = request.form.get('image_url')
            image_file = request.files.get('image_file')
            saved_path = None
            if image_file and image_file.filename:
                saved_path = save_image_file(image_file)
            if saved_path:
                product.image_url = saved_path
            else:
                product.image_url = image_url
            product.location = request.form.get('location')
            product.stock = int(request.form.get('stock', 0))
            
            db.session.commit()
            flash(f'Product "{product.title}" updated successfully!', 'success')
            return redirect(url_for('admin.manage_products'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating product: {str(e)}', 'danger')
    
    categories = ['Vegetables', 'Fruits', 'Grains', 'Seeds', 'Tools', 'Fertilizers', 'Equipment', 'Other']
    return render_template('admin_edit_product.html', product=product, categories=categories)

@admin_bp.route('/products/<int:product_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_product(product_id):
    """Delete a product"""
    product = Product.query.get_or_404(product_id)
    title = product.title
    
    try:
        db.session.delete(product)
        db.session.commit()
        flash(f'Product "{title}" deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting product: {str(e)}', 'danger')
    
    return redirect(url_for('admin.manage_products'))

# ==================== CONSULTANTS MANAGEMENT ====================

@admin_bp.route('/consultants')
@login_required
@admin_required
def manage_consultants():
    """List all consultants for management"""
    page = request.args.get('page', 1, type=int)
    consultants = Consultant.query.paginate(page=page, per_page=10)
    return render_template('admin_consultants.html', consultants=consultants)

@admin_bp.route('/consultants/<int:consultant_id>/edit', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_consultant(consultant_id):
    """Edit consultant details"""
    consultant = Consultant.query.get_or_404(consultant_id)
    
    if request.method == 'POST':
        try:
            consultant.specialization = request.form.get('specialization')
            consultant.experience_years = int(request.form.get('experience_years', 0))
            consultant.consultation_fee = float(request.form.get('consultation_fee', 0))
            consultant.bio = request.form.get('bio')
            consultant.availability = request.form.get('availability')
            
            db.session.commit()
            flash(f'Consultant "{consultant.user.full_name}" updated successfully!', 'success')
            return redirect(url_for('admin.manage_consultants'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating consultant: {str(e)}', 'danger')
    
    return render_template('admin_edit_consultant.html', consultant=consultant)

@admin_bp.route('/consultants/<int:consultant_id>/delete', methods=['POST'])
@login_required
@admin_required
def delete_consultant(consultant_id):
    """Delete a consultant (removes consultant status but keeps user account)"""
    consultant = Consultant.query.get_or_404(consultant_id)
    consultant_name = consultant.user.full_name
    
    try:
        consultant.user.is_consultant = False
        db.session.delete(consultant)
        db.session.commit()
        flash(f'Consultant "{consultant_name}" removed successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting consultant: {str(e)}', 'danger')
    
    return redirect(url_for('admin.manage_consultants'))

@admin_bp.route('/consultants/<int:consultant_id>/toggle-status', methods=['POST'])
@login_required
@admin_required
def toggle_consultant_status(consultant_id):
    """Toggle consultant availability status"""
    consultant = Consultant.query.get_or_404(consultant_id)
    
    try:
        current_status = consultant.availability
        consultant.availability = 'Available' if current_status != 'Available' else 'Unavailable'
        db.session.commit()
        flash(f'Consultant status updated to: {consultant.availability}', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error updating status: {str(e)}', 'danger')
    
    return redirect(url_for('admin.manage_consultants'))
