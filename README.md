# AgriFarma - Agricultural Solutions Platform

A comprehensive web platform connecting farmers, sellers, and agricultural consultants. Users can browse products, access expert advice, and participate in a community forum.

## 🌟 Features

### 1. **Responsive Navigation**
   - Beautiful sticky navbar with dropdown menus
   - Mobile-friendly hamburger menu
   - Quick access to all main sections

### 2. **Home Page**
   - Stunning image carousel/slider with 4 agricultural images
   - Featured products showcase
   - Latest blog posts
   - Statistics section
   - Call-to-action sections

### 3. **Marketplace**
   - Browse agricultural products
   - Filter by category
   - Product details with seller information
   - Add to cart functionality
   - Stock availability tracking

### 4. **Consultants Directory**
   - View expert consultants
   - Profile with experience and specialization
   - Rating and reviews
   - Consultation fees
   - Registration as consultant

### 5. **Community Forum**
   - Create and view forum posts
   - Discussion categories
   - Reply to posts
   - View count tracking
   - Active community engagement

### 6. **Authentication**
   - User registration with validation
   - Secure login system
   - Password hashing
   - Remember me functionality
   - User profile management

### 7. **Blog Section**
   - Create blog posts
   - Share agricultural knowledge
   - Categorized content
   - Comment functionality (expandable)

## 🎨 Design Features

- **Beautiful Bootstrap 5** integration
- **Custom CSS** with modern styling
- **Smooth animations** and transitions
- **Hover effects** on cards and buttons
- **Responsive layout** for all devices
- **Professional color scheme** (Green theme for agriculture)
- **Accessibility compliant**

## 🛠 Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLAlchemy with SQLite
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Icons**: Font Awesome 6

## 📋 Installation

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Setup Instructions

1. **Clone/Navigate to the project directory**
   ```powershell
   cd d:\AgriFarma
   ```

2. **Create a virtual environment**
   ```powershell
   python -m venv venv
   ```

3. **Activate virtual environment**
   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

4. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```powershell
   python app.py
   ```

6. **Open in browser**
   - Navigate to `http://localhost:5000`

## 📁 Project Structure

```
AgriFarma/
├── app.py                  # Main Flask application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── models/                # Database models
│   ├── users.py
│   ├── products.py
│   ├── posts.py
│   └── consultant.py
├── routes/                # Route blueprints
│   ├── auth_routes.py     # Login/Register
│   ├── shop_routes.py     # Marketplace
│   ├── blog_routes.py     # Blog posts
│   ├── consultant_routes.py # Consultant section
│   ├── forum_routes.py    # Community forum
│   └── admin_routes.py    # Admin panel
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── navbar.html        # Navigation bar
│   ├── footer.html        # Footer
│   ├── index.html         # Home page
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── marketplace.html   # Product listing
│   ├── consultant.html    # Consultants listing
│   ├── forum.html         # Forum listing
│   └── ... (other templates)
├── static/                # Static files
│   ├── css/
│   │   └── style.css      # Custom styles
│   ├── js/
│   │   └── main.js        # JavaScript utilities
│   └── images/
│       ├── slide1.jpg
│       ├── slide2.jpg
│       ├── slide3.jpg
│       └── slide4.jpg
└── instance/              # Instance folder (auto-created)
    └── agrifarma.db       # SQLite database
```

## 🚀 Key Pages

### 1. **Home Page** (`/`)
- Image slider with 4 agricultural photos
- Feature highlights
- CTA sections
- Featured products
- Latest blog posts
- Stats section

### 2. **Marketplace** (`/shop/`)
- All products listing
- Category filtering
- Product details page
- Add product functionality (logged-in users)

### 3. **Consultants** (`/consultants/`)
- Directory of expert consultants
- Individual consultant profiles
- Become consultant registration

### 4. **Forum** (`/forum/`)
- Community discussions
- Create new forum posts
- Reply to discussions
- View count tracking

### 5. **About Us** (`/about`)
- Mission statement
- Core values
- Features overview
- Contact information

### 6. **Authentication**
- **Register** (`/auth/register`) - Create new account
- **Login** (`/auth/login`) - User login
- **Logout** (`/auth/logout`) - Logout user

## 🔐 Security Features

- Password hashing with Werkzeug
- CSRF protection
- SQL Injection prevention via SQLAlchemy ORM
- Secure session management
- User authentication with Flask-Login
- Database constraints and relationships

## 📱 Responsive Design

- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (< 768px)

All pages are optimized for mobile viewing with Bootstrap's responsive grid system.

## 🎯 Image Slider Details

The home page features a beautiful Bootstrap carousel showcasing 4 images:
- `slide1.jpg` - Welcome/Hero image
- `slide2.jpg` - Products/Marketplace image
- `slide3.jpg` - Consultants image
- `slide4.jpg` - Community/Forum image

Each slide includes:
- High-quality agricultural imagery
- Overlay text with call-to-action
- Navigation controls (arrows and indicators)
- Auto-playing functionality

## 🎨 Customization

### Colors
Edit `/static/css/style.css` - CSS variables at the top:
```css
:root {
    --primary-color: #2ecc71;
    --secondary-color: #27ae60;
    --dark-color: #2c3e50;
    --light-color: #ecf0f1;
}
```

### Content
- Edit templates in `/templates/` folder
- Update database models in `/models/` folder

### Navigation
Edit `/templates/navbar.html` to add/remove menu items

## 🔄 Database Models

### User
- username, email, password_hash
- full_name, bio, profile_picture
- is_consultant, is_admin
- date_joined

### Product
- title, description, price, category
- image_url, stock
- seller_id (FK), date_posted

### Post (Blog)
- title, content
- image_url, category
- author_id (FK), date_posted

### Consultant
- specialization, experience_years
- consultation_fee, bio
- availability, rating
- user_id (FK)

### ForumPost & ForumReply
- Forum discussions and replies
- Categories, view tracking
- Author information

## 🌐 Accessible Without Login

The following pages are accessible to visitors without login:
- ✅ Home page
- ✅ Marketplace (view only)
- ✅ Consultants directory (view only)
- ✅ Forum (view only)
- ✅ About page
- ✅ Login/Register pages

**Login Required For:**
- Adding products
- Creating forum posts
- Becoming a consultant
- Creating blog posts

## 📞 Contact & Support

For issues or questions, users can:
- Visit the About page
- Contact form (can be added)
- Email: info@agrifarma.com

## 📝 License

This project is designed for educational and commercial use.

## 🚀 Future Enhancements

- Payment gateway integration
- Product reviews and ratings
- Chat/messaging system
- Notifications
- Advanced search filters
- Admin dashboard
- Email notifications
- Mobile app
- Weather API integration
- Price comparison tools

## 📞 Support

For help or questions about setup, refer to the Flask documentation:
- Flask: https://flask.palletsprojects.com/
- Bootstrap 5: https://getbootstrap.com/docs/5.0/
- SQLAlchemy: https://docs.sqlalchemy.org/

---

**Built with ❤️ for agricultural community**
