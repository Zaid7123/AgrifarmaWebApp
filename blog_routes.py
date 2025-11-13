from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, Post

blog_bp = Blueprint('blog', __name__, url_prefix='/blog')

@blog_bp.route('/')
def index():
    """View all blog posts"""
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(page=page, per_page=10)
    return render_template('blog.html', posts=posts)

@blog_bp.route('/post/<int:post_id>')
def view_post(post_id):
    """View a single post"""
    post = Post.query.get_or_404(post_id)
    return render_template('blog_post.html', post=post)

@blog_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_post():
    """Create a new blog post"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        category = request.form.get('category', 'General')
        
        if not title or not content:
            flash('Title and content are required!', 'danger')
            return redirect(url_for('blog.create_post'))
        
        post = Post(title=title, content=content, category=category, author_id=current_user.id)
        db.session.add(post)
        db.session.commit()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('blog.view_post', post_id=post.id))
    
    return render_template('create_post.html')
