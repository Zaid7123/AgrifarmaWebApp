from app import app, db
from models import Product
import json

with app.app_context():
    products = Product.query.all()
    print('count', len(products))
    out = []
    for p in products:
        out.append({'id': p.id, 'title': p.title, 'image_url': p.image_url, 'location': p.location})
    print(json.dumps(out, ensure_ascii=False, indent=2))
