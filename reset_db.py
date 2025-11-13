"""Reset the database: drop all tables, create fresh schema, create default admin user.

Usage:
    python scripts/reset_db.py

This will remove ALL data.
"""
import os
import sys

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app import app, db
from models import User

ADMIN_USERNAME = 'admin'
ADMIN_EMAIL = 'admin@agrifarma.com'
ADMIN_PASSWORD = 'admin123'

with app.app_context():
    print('Dropping all tables...')
    db.drop_all()
    print('Creating schema...')
    db.create_all()

    # Create default admin
    admin = User(username=ADMIN_USERNAME, email=ADMIN_EMAIL, full_name='Administrator', role='admin', is_admin=True)
    admin.set_password(ADMIN_PASSWORD)
    db.session.add(admin)
    db.session.commit()
    print('Created default admin:')
    print(f'  username: {ADMIN_USERNAME}')
    print(f'  password: {ADMIN_PASSWORD}')
    print('\nDATABASE RESET COMPLETE')
