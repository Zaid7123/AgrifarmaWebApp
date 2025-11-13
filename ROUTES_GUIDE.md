# 📍 AgriFarma - Complete URL/Routes Guide

## Base URL
```
http://localhost:5000
```

---

## 🏠 PUBLIC ROUTES (No Login Required)

### Home & General
| Route | URL | Description |
|-------|-----|-------------|
| Home | `/` | Landing page with image slider |
| About | `/about` | About AgriFarma page |
| 404 Error | `/error/404` | Page not found |
| 500 Error | `/error/500` | Server error |

### Authentication
| Route | URL | Description |
|-------|-----|-------------|
| Login | `/auth/login` | User login page |
| Register | `/auth/register` | User registration page |
| Logout | `/auth/logout` | Logout user (requires login) |

### Marketplace (Browsing)
| Route | URL | Description |
|-------|-----|-------------|
| All Products | `/shop/` | Browse all products |
| By Category | `/shop/?category=Vegetables` | Filter by category |
| Product Detail | `/shop/product/1` | View single product |

### Consultants (Browsing)
| Route | URL | Description |
|-------|-----|-------------|
| All Consultants | `/consultants/` | Browse all consultants |
| Consultant Profile | `/consultants/1` | View consultant details |

### Forum (Reading)
| Route | URL | Description |
|-------|-----|-------------|
| All Topics | `/forum/` | View all forum posts |
| Topic Detail | `/forum/post/1` | View single discussion |

### Blog (Reading)
| Route | URL | Description |
|-------|-----|-------------|
| All Articles | `/blog/` | View all blog posts |
| Article Detail | `/blog/post/1` | Read single article |

---

## 🔒 PROTECTED ROUTES (Login Required)

### Marketplace (Selling)
| Route | URL | Method | Description |
|-------|-----|--------|-------------|
| Add Product | `/shop/add` | GET/POST | Create new product |
| Edit Product | `/shop/edit/1` | GET/POST | Update product (future) |
| Delete Product | `/shop/delete/1` | POST | Delete product (future) |

### Blog (Writing)
| Route | URL | Method | Description |
|-------|-----|--------|-------------|
| Create Post | `/blog/create` | GET/POST | Write new article |
| Edit Post | `/blog/edit/1` | GET/POST | Update article (future) |
| Delete Post | `/blog/delete/1` | POST | Delete article (future) |

### Forum (Participation)
| Route | URL | Method | Description |
|-------|-----|--------|-------------|
| Create Post | `/forum/create` | GET/POST | Start new discussion |
| Reply to Post | `/forum/post/1/reply` | POST | Add reply to discussion |
| Delete Post | `/forum/delete/1` | POST | Delete post (future) |

### Consultants (Registration)
| Route | URL | Method | Description |
|-------|-----|--------|-------------|
| Become Consultant | `/consultants/become-consultant` | GET/POST | Register as consultant |
| Edit Profile | `/consultants/edit` | GET/POST | Update profile (future) |
| View My Profile | `/consultants/me` | GET | My consultant profile (future) |

### Admin (Admin Only)
| Route | URL | Description |
|-------|-----|-------------|
| Admin Dashboard | `/admin/` | Admin control panel |

---

## 📊 ROUTE BLUEPRINT BREAKDOWN

### auth_routes.py
```
/auth/register         - User registration
/auth/login           - User login  
/auth/logout          - User logout
```

### shop_routes.py
```
/shop/                - Marketplace (browse)
/shop/product/<id>    - Product details
/shop/add             - Add product (login required)
```

### blog_routes.py
```
/blog/                - Blog listing
/blog/post/<id>       - View blog post
/blog/create          - Create post (login required)
```

### consultant_routes.py
```
/consultants/         - Browse consultants
/consultants/<id>     - Consultant profile
/consultants/become-consultant  - Register as consultant
```

### forum_routes.py
```
/forum/               - Forum topics
/forum/post/<id>      - View discussion
/forum/create         - Create topic (login required)
/forum/post/<id>/reply - Reply to topic (login required)
```

### admin_routes.py
```
/admin/               - Admin dashboard (admin only)
```

---

## 🔗 NAVIGATION LINK MAPPING

### From Navbar
```
Home ──────────────────────────→ /
Marketplace ───────────────────→ /shop/
Consultants ───────────────────→ /consultants/
Forum ─────────────────────────→ /forum/
About ─────────────────────────→ /about
Login ─────────────────────────→ /auth/login
Register ──────────────────────→ /auth/register
```

### From User Menu (When Logged In)
```
Write Blog Post ────────────────→ /blog/create
Add Product ────────────────────→ /shop/add
Create Forum Post ──────────────→ /forum/create
Become Consultant ──────────────→ /consultants/become-consultant
Logout ─────────────────────────→ /auth/logout
```

---

## 📱 EXAMPLE USER FLOWS

### Visitor Flow
```
1. Visit home page         → /
2. View image slider       ↓ (on home page)
3. Browse marketplace      → /shop/
4. View consultant directory → /consultants/
5. Read forum              → /forum/
6. Click About             → /about
7. Click Register          → /auth/register
8. Create account          ↓ (POST to /auth/register)
9. Login                   → /auth/login
10. Now logged in!         ↓ (POST to /auth/login)
```

### Seller Flow
```
1. Login                   → /auth/login
2. Go to marketplace       → /shop/
3. Click "Add Product"     → /shop/add
4. Fill form & submit      ↓ (POST to /shop/add)
5. View new product        → /shop/product/[new-id]
6. View all products       → /shop/
```

### Consultant Flow
```
1. Login                   → /auth/login
2. Browse consultants      → /consultants/
3. Click "Become Consultant" → /consultants/become-consultant
4. Fill form & submit      ↓ (POST)
5. View consultant profile → /consultants/[consultant-id]
```

### Forum User Flow
```
1. Visit forum             → /forum/
2. Browse discussions      ↓ (read-only)
3. Login to participate    → /auth/login
4. Return to forum         → /forum/
5. Click "Create Post"     → /forum/create
6. Write & submit          ↓ (POST to /forum/create)
7. View discussion         → /forum/post/[new-id]
8. Reply to post           → /forum/post/[id]/reply
```

---

## 🔄 API-LIKE BEHAVIOR

### Form Submissions (POST Requests)

**User Registration**
```
POST /auth/register
Data: username, email, password, confirm_password
Response: Redirect to login or back to register with error
```

**User Login**
```
POST /auth/login
Data: username, password, remember (optional)
Response: Redirect to home or next page
```

**Add Product**
```
POST /shop/add
Data: title, description, price, category, stock
Response: Redirect to product page
```

**Create Forum Post**
```
POST /forum/create
Data: title, content, category
Response: Redirect to post view
```

**Reply to Forum Post**
```
POST /forum/post/<id>/reply
Data: content
Response: Redirect to post view
```

---

## 📄 PAGINATION

All listing pages support pagination via `?page=N` parameter:

```
/shop/?page=1           - First page of products
/shop/?page=2           - Second page of products
/consultants/?page=1    - First page of consultants
/forum/?page=1          - First page of forum posts
/blog/?page=1           - First page of blog posts
```

---

## 🔍 FILTERING

### By Category
```
/shop/?category=Vegetables     - All vegetables
/shop/?category=Fruits         - All fruits
/shop/?category=Grains         - All grains
/shop/?category=Equipment      - All equipment
```

---

## 📌 QUICK REFERENCE

### Must-Know URLs
```
Home Page:        http://localhost:5000/
Marketplace:      http://localhost:5000/shop/
Consultants:      http://localhost:5000/consultants/
Forum:            http://localhost:5000/forum/
Login:            http://localhost:5000/auth/login
Register:         http://localhost:5000/auth/register
About:            http://localhost:5000/about
```

### Forms to Submit
```
Register form    → /auth/register (POST)
Login form       → /auth/login (POST)
Add product      → /shop/add (POST)
Create forum     → /forum/create (POST)
Add reply        → /forum/post/1/reply (POST)
Create blog      → /blog/create (POST)
```

---

## 🚀 TESTING CHECKLIST

### Public Access (No Login)
- [ ] Visit `/` - See home page with slider
- [ ] Visit `/about` - See about page
- [ ] Visit `/shop/` - See marketplace
- [ ] Visit `/shop/product/1` - See product (if exists)
- [ ] Visit `/consultants/` - See consultants
- [ ] Visit `/forum/` - See forum
- [ ] Visit `/auth/login` - See login form
- [ ] Visit `/auth/register` - See register form

### After Login
- [ ] Visit `/shop/add` - Access add product form
- [ ] Visit `/forum/create` - Access create forum form
- [ ] Visit `/blog/create` - Access create blog form
- [ ] Visit `/consultants/become-consultant` - Become consultant
- [ ] Click logout - Return to home

### 404 Test
- [ ] Visit `/nonexistent/page` - See 404 error page

---

## 📊 ROUTE STATISTICS

```
Total Routes:           25+
Public Routes:          15
Protected Routes:       10
HTTP Methods:           GET, POST
Blueprints:            6
Models:                6
Templates:             20
Static Files:          2
```

---

## 🎯 URL NAMING CONVENTION

```
/[blueprint]/                  - List view
/[blueprint]/[id]             - Detail view
/[blueprint]/create           - Create form
/[blueprint]/edit/[id]        - Edit form (future)
/[blueprint]/delete/[id]      - Delete action (future)
/[blueprint]/[action]/[id]    - Custom action
```

---

## ✅ All Routes Summary

| Blueprint | Count | Public | Protected |
|-----------|-------|--------|-----------|
| Root (/) | 2 | 2 | 0 |
| Auth | 3 | 2 | 1 |
| Shop | 3 | 2 | 1 |
| Blog | 3 | 2 | 1 |
| Consultant | 3 | 2 | 1 |
| Forum | 4 | 2 | 2 |
| Admin | 1 | 0 | 1 |
| **TOTAL** | **19** | **13** | **7** |

---

**Happy exploring! 🚀**
