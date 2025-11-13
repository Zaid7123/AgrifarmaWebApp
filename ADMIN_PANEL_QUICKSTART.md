# Admin Panel Setup & Quick Start Guide

## 🚀 Quick Access

Your admin panel is now fully operational! 

**Access URL**: `http://127.0.0.1:5000/admin/`

## 👤 How to Get Admin Access

Your current user account needs admin privileges. To enable admin features:

### Option 1: Via Database (Fastest)
Edit your seeding data or use Flask shell:

```python
python
>>> from app import app, db
>>> from models import User
>>> with app.app_context():
...     user = User.query.filter_by(username='admin').first()
...     if user:
...         user.is_admin = True
...         db.session.commit()
...         print(f"✅ {user.username} is now an admin!")
```

### Option 2: Check seed_data.py
The system creates a default admin user during seeding. Login with those credentials.

## 📋 Admin Panel Features

### Dashboard (`/admin/`)
✅ View total statistics (Users, Products, Consultants)
✅ Quick overview of recent products
✅ Direct access to all management sections

### Product Management (`/admin/products/`)
✅ **View Products**: See all products with pagination
✅ **Add Products**: Create new marketplace products
✅ **Edit Products**: Update product details, prices, images, stock
✅ **Delete Products**: Remove products from marketplace

**Quick Actions**: 
- Add Product: Click "Add Product" button
- Edit: Click pencil icon on any product
- Delete: Click trash icon on any product

### Consultant Management (`/admin/consultants/`)
✅ **View Consultants**: Browse all consultant profiles
✅ **Edit Consultants**: Update specialization, fees, bio, availability
✅ **Toggle Status**: Quick availability switch (Available/Unavailable)
✅ **Remove Consultants**: Revoke consultant status

**Quick Actions**:
- Edit: Click "Edit Details" on any consultant card
- Toggle Status: Click "Toggle Status" button
- Remove: Click "Remove" button

## 🔐 Security Features

- ✅ **Admin-only access**: Requires `is_admin=True` flag
- ✅ **Login required**: Must be authenticated
- ✅ **Error handling**: Graceful error messages
- ✅ **Confirmation dialogs**: Prevent accidental deletions
- ✅ **Database validation**: All inputs validated

## 📱 Responsive Design

Admin panel is fully responsive:
- ✅ Desktop (1200px+): Full table views
- ✅ Tablet (768px-1199px): Card-based layouts
- ✅ Mobile (320px-767px): Stacked cards with button groups

## 🎯 Common Tasks

### Adding a New Product
1. Go to `/admin/` (Admin Dashboard)
2. Click "Add New Product" button
3. Fill in: Name, Category, Price, Stock, Description, Image URL, Location
4. Click "Add Product"

### Updating Consultant Information
1. Go to `/admin/consultants/`
2. Click "Edit Details" on a consultant card
3. Update: Specialization, Experience, Fee, Availability, Bio
4. Click "Update Consultant"

### Managing Inventory
1. Go to `/admin/products/`
2. Find the product
3. Click the edit button (pencil icon)
4. Update stock quantity
5. Click "Update Product"

### Removing Inactive Consultants
1. Go to `/admin/consultants/`
2. Find the consultant
3. Click "Remove" button
4. Confirm the action
5. Consultant status is revoked (user account preserved)

## 📊 Dashboard Overview

### Statistics Cards
- **Total Users**: Click to see user count
- **Total Products**: Click "Manage products →" for full view
- **Total Consultants**: Click "Manage consultants →" for full view

### Recent Products Table
Shows last 5 products added with:
- Product name and seller
- Category (as badge)
- Price in Rs.
- Stock status
- Quick edit/delete options

## 🌍 Access from Navbar

Once logged in as admin:
1. Click your username (top right)
2. Select "Admin Panel" from dropdown
3. Directly access admin features

## 🛠️ Troubleshooting

### "Access Denied - Admin privileges required"
**Cause**: Your user account doesn't have `is_admin=True`
**Solution**: See "How to Get Admin Access" section above

### Admin Panel link not showing in menu
**Cause**: Not logged in as admin
**Solution**: Make sure your account has admin privileges enabled

### Page won't load or 404 error
**Cause**: Admin routes not registered
**Solution**: Restart the app with `python app.py`

### Database errors when saving
**Cause**: Invalid input data
**Solution**: Check error message in flash notification and fill required fields

## 📚 Full Documentation

For detailed documentation, see: `ADMIN_PANEL_GUIDE.md`

Covers:
- Complete URL reference
- Database operations
- Security & permissions
- Best practices
- Tips & troubleshooting

## 🎨 UI Features

- **Bootstrap 5**: Modern, responsive design
- **Font Awesome Icons**: Intuitive visual cues
- **Color-coded Badges**: Quick status recognition
- **Pagination**: Handle large datasets
- **Confirmation Dialogs**: Prevent accidental actions
- **Flash Messages**: Clear success/error feedback
- **Responsive Tables**: Adapt to screen size
- **Card Grid Layout**: Consultants display in grid

## ✨ Highlights

### Smart Features
✅ Image preview in edit forms
✅ Seller information display
✅ Product date tracking
✅ Consultant rating system
✅ Quick status toggles
✅ Pagination for large lists
✅ Form validation
✅ Error recovery

### User Experience
✅ Intuitive navigation
✅ One-click actions
✅ Clear feedback messages
✅ Confirmation for destructive actions
✅ Mobile-friendly interface
✅ Tooltip help

## 🚀 Next Steps

1. **Login** with your account
2. **Make yourself admin** (see setup section)
3. **Visit Admin Panel** at `/admin/`
4. **Explore** the dashboard and features
5. **Add/Edit** products and consultants
6. **Monitor** statistics and activity

---

## Example Usage

### Adding Your First Product

```
1. Login to http://127.0.0.1:5000
2. Click username → "Admin Panel"
3. Click "Add New Product" button
4. Fill in:
   - Name: "Organic Tomatoes"
   - Category: "Vegetables"
   - Price: 150
   - Stock: 50
   - Description: "Fresh organic tomatoes from local farm"
   - Image URL: "https://via.placeholder.com/300x200?text=Tomatoes"
   - Location: "Rajo Khanani Bus Stop, Talhar, Badin, Sindh, Pakistan"
5. Click "Add Product"
6. ✅ Product added successfully!
7. See it in Products list
```

### Managing a Consultant

```
1. Go to Admin Panel
2. Click "View All Consultants"
3. Find consultant card
4. Click "Edit Details"
5. Update:
   - Specialization: "Organic Farming Specialist"
   - Experience: 15 years
   - Fee: 500 Rs. per session
   - Availability: "Available"
   - Bio: "Expert in sustainable agriculture..."
6. Click "Update Consultant"
7. ✅ Consultant updated!
```

---

**Your admin panel is ready to use!** 🎉

Start at: `http://127.0.0.1:5000/admin/`
