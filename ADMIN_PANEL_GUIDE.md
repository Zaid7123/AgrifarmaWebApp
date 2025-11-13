# Admin Panel Documentation

## Overview

The AgriFarma Admin Panel is a comprehensive management interface for controlling consultants and products. Only users with `is_admin=True` can access the admin panel.

## Access

### How to Access Admin Panel

1. **Login** to your account
2. **Navigate** to your user dropdown menu (top right corner)
3. **Click** "Admin Panel" (only visible for admin users)
4. Alternatively, go directly to: `http://127.0.0.1:5000/admin/`

### Accessing Admin Panel in Navbar

The Admin Panel link appears in the user dropdown menu for admin users:
- Located at: User Dropdown → Admin Panel
- Icon: <i class="fas fa-cogs"></i> Cogs icon

## Admin Dashboard

### Overview

The main admin dashboard displays:

- **Total Users**: Count of all registered users
- **Total Products**: Count of all products in marketplace
- **Total Consultants**: Count of all active consultants
- **Recent Products**: Last 5 products added (with quick edit/delete options)

### Dashboard Statistics Cards

Each card displays:
- **Total Users Card** (Blue): All registered platform users
- **Total Products Card** (Green): All marketplace products with link to product management
- **Total Consultants Card** (Cyan): All active consultants with link to consultant management

### Quick Actions

From the dashboard, you can:
- View all products (click "View All Products")
- Add new product (click "Add New Product")
- View all consultants (click "View All Consultants")
- Edit/Delete recent products from the table

---

## Product Management

### Accessing Product Management

**Route**: `/admin/products`

**Path**: Admin Dashboard → Product Management Section → "View All Products"

### Managing Products

#### View All Products

- **Page**: `/admin/products`
- **Display**: Table format with pagination (10 products per page)
- **Columns**:
  - Product Name (with seller info)
  - Category (badge)
  - Price (Rs.)
  - Stock (badge: green if in stock, red if out)
  - Location
  - Actions (Edit, Delete)

#### Add New Product

**Route**: `/admin/products/add`

**Steps**:
1. Click "Add Product" button from Products page or Dashboard
2. Fill in product details:
   - **Product Name**: Required, unique descriptive name
   - **Category**: Select from predefined list (Vegetables, Fruits, Grains, Seeds, Tools, Fertilizers, Equipment, Other)
   - **Price**: Required, in Pakistani Rupees (Rs.)
   - **Stock**: Quantity available
   - **Description**: Detailed product information
   - **Image URL**: Link to product image (optional)
   - **Location**: Geographic location (City, District, Province, Country)
3. Click "Add Product" to save

**Product Categories**:
- Vegetables
- Fruits
- Grains
- Seeds
- Tools
- Fertilizers
- Equipment
- Other

**Validation**:
- Product Name: Required
- Category: Required
- Price: Required, numeric
- Stock: Required, numeric (>=0)
- Description: Required
- Image URL: Optional but recommended
- Location: Optional

#### Edit Product

**Route**: `/admin/products/<id>/edit`

**Steps**:
1. Click the **Edit** button (pencil icon) on the Products page
2. Modify any product details:
   - Title
   - Description
   - Price
   - Category
   - Image URL (with preview of current image)
   - Location
   - Stock
3. Review seller info and date added (read-only)
4. Click "Update Product" to save

**Features**:
- **Image Preview**: See current product image
- **Seller Info**: Shows who added the product
- **Product ID**: Unique identifier
- **Date Added**: When product was created

#### Delete Product

**Route**: `/admin/products/<id>/delete`

**Methods**:
1. **From Products List**: Click the **Delete** button (trash icon)
2. **From Edit Page**: Scroll to "Danger Zone" section and click "Delete This Product"

**Confirmation**: Browser will ask for confirmation before deletion

**Effect**: Product is permanently removed from marketplace

**Warning**: Cannot be undone!

---

## Consultant Management

### Accessing Consultant Management

**Route**: `/admin/consultants`

**Path**: Admin Dashboard → Consultant Management Section → "View All Consultants"

### Managing Consultants

#### View All Consultants

- **Page**: `/admin/consultants`
- **Display**: Card grid layout with pagination (10 consultants per page)
- **Card Shows**:
  - Name and username
  - Current availability status (green=Available, yellow=Unavailable)
  - Profile picture
  - Specialization, Experience, Fee
  - Rating and review count
  - Bio preview

#### Edit Consultant

**Route**: `/admin/consultants/<id>/edit`

**Fields You Can Edit**:

1. **Specialization**: Area of expertise
   - e.g., "Organic Farming", "Soil Management", "Pest Control"

2. **Years of Experience**: Numeric value (0-70)

3. **Consultation Fee**: Price in Pakistani Rupees
   - Displayed to clients

4. **Availability Status**: Select from:
   - Available
   - Unavailable
   - On Leave

5. **Bio/Description**: Detailed professional biography
   - Showcase expertise and services
   - Share achievements
   - Build credibility

**Read-Only Fields** (Cannot be edited here):
- Full Name
- Username
- Email
- Rating
- Review Count

**Steps**:
1. Click the consultant card or "Edit Details" button
2. Modify the fields as needed
3. Click "Update Consultant" to save changes

#### Toggle Consultant Status

**Route**: `/admin/consultants/<id>/toggle-status`

**Function**: Quickly change availability status between "Available" and other statuses

**Method**: Click "Toggle Status" button on consultant card

**Statuses**:
- Available → Unavailable (or other)
- Unavailable → Available

**Usage**: Manage consultant availability without full edit

#### Delete Consultant

**Route**: `/admin/consultants/<id>/delete`

**Effect**:
- Removes consultant profile from system
- Revokes consultant status (sets `is_consultant=False`)
- User account remains intact

**Steps**:
1. Click "Remove" button on consultant card, OR
2. Go to Edit page → Danger Zone → "Remove Consultant"

**Confirmation**: Browser will ask for confirmation

**Note**: The user account is NOT deleted, only the consultant status is removed

---

## Security & Permissions

### Admin Check

The `@admin_required` decorator ensures:
- User must be authenticated
- User must have `is_admin=True`
- Access denied otherwise with error message

### Authentication Required

All admin routes require login via `@login_required` decorator

### Error Handling

- **Not authenticated**: Redirected to login page
- **Not admin**: Redirected to home page with "Access denied" message
- **Database errors**: Flash message displays error details

---

## Database Operations

### Product Operations

```python
# Add Product
product = Product(
    title="...",
    description="...",
    price=100.0,
    category="...",
    image_url="...",
    location="...",
    stock=10,
    seller_id=admin_user_id
)
db.session.add(product)
db.session.commit()

# Edit Product
product = Product.query.get(id)
product.title = "new title"
db.session.commit()

# Delete Product
product = Product.query.get(id)
db.session.delete(product)
db.session.commit()
```

### Consultant Operations

```python
# Edit Consultant
consultant = Consultant.query.get(id)
consultant.specialization = "..."
consultant.availability = "Available"
db.session.commit()

# Delete Consultant
consultant = Consultant.query.get(id)
consultant.user.is_consultant = False
db.session.delete(consultant)
db.session.commit()
```

---

## URL Reference

### Dashboard
- `/admin/` - Main admin dashboard

### Products
- `/admin/products/` - List all products
- `/admin/products/add` - Add new product (GET: form, POST: save)
- `/admin/products/<id>/edit` - Edit product (GET: form, POST: update)
- `/admin/products/<id>/delete` - Delete product (POST only)

### Consultants
- `/admin/consultants/` - List all consultants
- `/admin/consultants/<id>/edit` - Edit consultant (GET: form, POST: update)
- `/admin/consultants/<id>/delete` - Delete consultant (POST only)
- `/admin/consultants/<id>/toggle-status` - Toggle availability (POST only)

---

## Tips & Best Practices

### Product Management
1. ✅ Always add meaningful product descriptions
2. ✅ Include product images for better visibility
3. ✅ Set accurate stock quantities
4. ✅ Use correct categories for easy filtering
5. ✅ Include location information for customers
6. ❌ Don't delete products with active orders (notify users first)

### Consultant Management
1. ✅ Update consultant bios to attract clients
2. ✅ Set realistic consultation fees
3. ✅ Maintain accurate availability status
4. ✅ Review consultant ratings and feedback
5. ✅ Remove consultants who become inactive
6. ❌ Don't remove consultants without notifying them

### General Admin Practices
1. ✅ Regularly monitor products and consultants
2. ✅ Keep consultant information up-to-date
3. ✅ Remove spam or inappropriate products
4. ✅ Respond to user issues promptly
5. ✅ Maintain data integrity and accuracy

---

## Troubleshooting

### "Access denied. Admin privileges required."
**Solution**: Ask the super admin to set your `is_admin` flag to `True` in the database

### Product not saving
**Possible causes**:
- Missing required fields
- Invalid price format
- Database connection issue
**Solution**: Check the error message and fill all required fields

### Can't edit consultant details
**Possible cause**: You may not have permission
**Solution**: Ensure you're logged in as admin

### Page won't load
**Possible causes**:
- Database connection issue
- Server error
**Solution**: Check server logs and refresh page

---

## Making Users Admins

To make a user an admin, update the database directly:

```python
# In Flask shell or seed script
from app import app, db
from models import User

with app.app_context():
    user = User.query.filter_by(username='username').first()
    user.is_admin = True
    db.session.commit()
    print(f"{user.username} is now an admin!")
```

Or modify in `seed_data.py`:
```python
admin_user = User(
    username='admin',
    email='admin@example.com',
    full_name='Administrator',
    is_admin=True  # ← Make them admin
)
admin_user.set_password('password')
db.session.add(admin_user)
```

---

## Version History

- **v1.0** (Nov 12, 2025): Initial admin panel release
  - Product management (add, edit, delete)
  - Consultant management (edit, delete, toggle status)
  - Statistics dashboard
  - Pagination support
  - Bootstrap 5 UI
  - Security with admin decorator

---

## Support

For issues or questions:
1. Check this documentation
2. Review the troubleshooting section
3. Check Flask/SQLAlchemy logs
4. Contact system administrator
