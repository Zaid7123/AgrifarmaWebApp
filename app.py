from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_login import LoginManager, login_user, logout_user, current_user
from config import DevelopmentConfig
import os

# Import models and db from models module
from models import db, User, Product, Post, Consultant, ForumPost, ForumReply
from db_utils import init_db_utils

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

# Initialize database utilities (must be before db.init_app)
init_db_utils(app)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'info'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Import and register blueprints (must be after db initialization)
from routes.auth_routes import auth_bp
from routes.blog_routes import blog_bp
from routes.shop_routes import shop_bp
from routes.consultant_routes import consultant_bp
from routes.forum_routes import forum_bp
from routes.admin_routes import admin_bp

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(blog_bp)
app.register_blueprint(shop_bp)
app.register_blueprint(consultant_bp)
app.register_blueprint(forum_bp)
app.register_blueprint(admin_bp)

# Home page route
@app.route('/')
def index():
    """Home page - visible to all users"""
    try:
        featured_products = Product.query.limit(6).all()
        recent_posts = Post.query.order_by(Post.date_posted.desc()).limit(3).all()

        # Live counts for stats section
        products_count = Product.query.count()
        users_count = User.query.count()
        # Sellers = distinct users who have listed products
        sellers_count = db.session.query(Product.seller_id).distinct().count()
        consultants_count = Consultant.query.count()
    except Exception:
        # If DB access fails, fall back to empty lists and zero counts
        featured_products = []
        recent_posts = []
        products_count = 0
        users_count = 0
        sellers_count = 0
        consultants_count = 0

    return render_template('index.html', 
                         featured_products=featured_products,
                         recent_posts=recent_posts,
                         products_count=products_count,
                         users_count=users_count,
                         sellers_count=sellers_count,
                         consultants_count=consultants_count)

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

# Error handlers
@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
