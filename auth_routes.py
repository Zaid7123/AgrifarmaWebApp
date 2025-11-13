from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from werkzeug.security import generate_password_hash
from models import db, User
from db_utils import retry_on_io_error
import time

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    """Register a new user"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        role = request.form.get('role', 'user')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required!', 'danger')
            return redirect(url_for('auth.register'))
        
        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('auth.register'))
        
        # Use retry logic for database queries
        @retry_on_io_error(max_retries=3)
        def check_username_exists():
            return User.query.filter_by(username=username).first()
        
        @retry_on_io_error(max_retries=3)
        def check_email_exists():
            return User.query.filter_by(email=email).first()
        
        try:
            if check_username_exists():
                flash('Username already exists!', 'danger')
                return redirect(url_for('auth.register'))
            
            if check_email_exists():
                flash('Email already exists!', 'danger')
                return redirect(url_for('auth.register'))
        except Exception as e:
            flash(f'Database error: {str(e)}', 'danger')
            return redirect(url_for('auth.register'))
        
        # Create new user with role
        user = User(username=username, email=email, role=role)
        # mark flags for consultant/admin for backward compatibility
        if role == 'consultant':
            user.is_consultant = True
        if role == 'admin':
            user.is_admin = True

        user.set_password(password)
        
        try:
            @retry_on_io_error(max_retries=3)
            def add_user():
                db.session.add(user)
                db.session.commit()
            
            add_user()
        except Exception as e:
            db.session.rollback()
            flash(f'Registration failed: {str(e)}', 'danger')
            return redirect(url_for('auth.register'))
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('auth.login'))
    
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login user"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash('Username and password required!', 'danger')
            return redirect(url_for('auth.login'))
        
        try:
            @retry_on_io_error(max_retries=3)
            def get_user():
                return User.query.filter_by(username=username).first()
            
            user = get_user()
        except Exception as e:
            flash(f'Database connection error: {str(e)}. Please try again.', 'danger')
            return redirect(url_for('auth.login'))
        
        if user and user.check_password(password):
            login_user(user, remember=request.form.get('remember'))
            next_page = request.args.get('next')
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Invalid username or password!', 'danger')
    
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    """Logout user"""
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))
