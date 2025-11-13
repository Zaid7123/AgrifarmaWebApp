"""
Small utility to replace 'Areesha' with 'Zaid' in product locations.
Run from project root:
    python .\scripts\update_locations.py
This will update Product.location values that contain the substring 'Areesha' and commit the changes.
"""
from app import app
from models import db, Product

def main():
    with app.app_context():
        # Find any product locations that mention 'Areesha' (case-insensitive)
        items = Product.query.filter(Product.location != None).all()
        matches = [p for p in items if 'areesha' in p.location.lower()]
        if not matches:
            print('No product locations containing "Areesha" found.')
            return

        print(f'Found {len(matches)} product(s) to update:')
        target = 'Zaid Fertilizers, Badin, Sindh, Pakistan'
        for p in matches:
            old = p.location
            # Replace the whole location string with the standardized target
            p.location = target
            print(f' - id={p.id}: "{old}" -> "{p.location}"')

        db.session.commit()
        print('Update committed.')

if __name__ == '__main__':
    main()
