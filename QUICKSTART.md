# AgriFarma - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### Step 1: Navigate to Project Directory
```powershell
cd d:\AgriFarma
```

### Step 2: Create Virtual Environment
```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 5: Run the Application
```powershell
python app.py
```

## 📍 Access the Website

Open your browser and go to:
```
http://localhost:5000
```

## 🎯 What You'll See

### Home Page Features:
- ✅ Beautiful image slider with 4 agricultural photos
- ✅ Feature highlights
- ✅ Featured products showcase
- ✅ Latest blog posts
- ✅ Statistics section
- ✅ Call-to-action sections

### Navigation Accessible Without Login:
- **Home** - Landing page with slider
- **Marketplace** - Browse all agricultural products
- **Consultants** - View expert consultants directory
- **Forum** - Read community discussions
- **About** - Learn more about AgriFarma
- **Login/Register** - User authentication pages

### Features Requiring Login:
- Add products to marketplace
- Create forum posts
- Write blog articles
- Become a consultant
- Reply to discussions

## 🔐 Test Account (After Registration)

1. Click **Register** in the navbar
2. Create an account with:
   - Username: `testuser`
   - Email: `test@agrifarma.com`
   - Password: `SecurePass123!`

3. Click **Login** and use your credentials

## 📱 Responsive Design

The website works perfectly on:
- 📱 Mobile phones (320px+)
- 📱 Tablets (768px+)
- 🖥️ Desktop screens (1200px+)

## 🎨 Visual Features

- **Beautiful Green Theme** - Perfect for agriculture
- **Smooth Animations** - Professional transitions
- **Bootstrap 5** - Modern responsive framework
- **Hover Effects** - Interactive UI elements
- **Professional Cards** - Clean, modern design

## 📸 Image Slider Details

The home page carousel includes:
- `slide1.jpg` - Welcome/Agriculture Hero image
- `slide2.jpg` - Products/Marketplace image
- `slide3.jpg` - Consultants/Expert Services image
- `slide4.jpg` - Community/Forum image

Auto-plays every 5 seconds with navigation controls!

## 🗂️ Project Structure Recap

```
AgriFarma/
├── app.py              ← Main Flask app (START HERE)
├── config.py           ← Configuration settings
├── requirements.txt    ← Dependencies
├── templates/          ← HTML pages
├── static/             ← CSS, JS, Images
├── routes/             ← Blueprint routes
├── models/             ← Database models
└── README.md           ← Full documentation
```

## 🛠️ Troubleshooting

### Virtual Environment Not Activating?
```powershell
# Try this alternative activation script
.\venv\Scripts\activate.bat
```

### Port 5000 Already in Use?
Edit `app.py` last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Database Not Creating?
The database auto-creates when you run `python app.py`. Check for `agrifarma.db` in the `instance/` folder.

### Import Errors?
Make sure virtual environment is activated:
```powershell
# You should see (venv) in your terminal prompt
(venv) PS d:\AgriFarma>
```

## 📚 Key Files to Know

| File | Purpose |
|------|---------|
| `app.py` | Main application with all models |
| `config.py` | Database & app configuration |
| `templates/base.html` | Main template wrapper |
| `templates/index.html` | Home page with slider |
| `templates/navbar.html` | Navigation bar |
| `static/css/style.css` | Custom styling |
| `static/js/main.js` | JavaScript utilities |

## 🌟 Next Steps

1. **Customize Colors**: Edit `static/css/style.css` CSS variables
2. **Add Your Content**: Create posts, products, and consultants via the web interface
3. **Deploy**: Use Heroku, PythonAnywhere, or your preferred hosting
4. **Integrate Payments**: Add Stripe or PayPal integration
5. **Add Features**: Extend with chat, notifications, or messaging

## 📞 Common Pages URLs

| Page | URL |
|------|-----|
| Home | `http://localhost:5000/` |
| Marketplace | `http://localhost:5000/shop/` |
| Consultants | `http://localhost:5000/consultants/` |
| Forum | `http://localhost:5000/forum/` |
| About | `http://localhost:5000/about` |
| Login | `http://localhost:5000/auth/login` |
| Register | `http://localhost:5000/auth/register` |
| Add Product | `http://localhost:5000/shop/add` |
| Create Forum Post | `http://localhost:5000/forum/create` |
| Become Consultant | `http://localhost:5000/consultants/become-consultant` |

## ✅ Testing Checklist

- [ ] Home page loads with image slider
- [ ] Navigation menu displays all links
- [ ] Marketplace shows products (empty initially)
- [ ] Consultants page displays (empty initially)
- [ ] Forum page shows (no posts initially)
- [ ] Login page works
- [ ] Register page works
- [ ] About page loads
- [ ] Footer displays on all pages
- [ ] Mobile responsive on phone browser

## 🎉 You're All Set!

Your beautiful AgriFarma website is ready to use. Start exploring and building your agricultural community!

---

**Need Help?** Check the full README.md for detailed documentation.

**Enjoy! 🌾**
