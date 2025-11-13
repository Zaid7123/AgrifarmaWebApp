"""List admin users in the database."""
import os
import sys

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app import app
from models import User

with app.app_context():
    admins = User.query.filter_by(is_admin=True).all()
    if not admins:
        print('No admin users found')
    else:
        for u in admins:
            print(f"{u.id} | {u.username} | {u.email} | {u.full_name}")
