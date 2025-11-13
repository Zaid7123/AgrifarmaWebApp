"""Make a user an admin.

Usage:
    python scripts/make_admin.py --username zaidsamoon

If the user doesn't exist the script will create a minimal account with a temporary password
(which you should change immediately).
"""
import argparse
import os
import sys

# Ensure project root is on sys.path so imports work when script is executed
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app import app, db
from models import User

parser = argparse.ArgumentParser(description='Make a user an admin')
parser.add_argument('--username', '-u', required=True, help='Username to promote to admin')
args = parser.parse_args()

with app.app_context():
    username = args.username
    user = User.query.filter_by(username=username).first()
    if user:
        if user.is_admin:
            print(f"User '{username}' is already an admin.")
        else:
            user.is_admin = True
            db.session.commit()
            print(f"User '{username}' has been granted admin privileges.")
    else:
        # Create a minimal user with a temporary password
        temp_password = 'change_me_123'
        user = User(username=username, email=f"{username}@example.com", full_name=username, is_admin=True)
        user.set_password(temp_password)
        db.session.add(user)
        db.session.commit()
        print(f"User '{username}' did not exist and was created with temporary password '{temp_password}'.")
        print("Please ask the user to change their password immediately or change it via the database.")
