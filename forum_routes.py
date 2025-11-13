from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from models import db, ForumPost, ForumReply

forum_bp = Blueprint('forum', __name__, url_prefix='/forum')

@forum_bp.route('/')
def forum():
    """View all forum posts"""
    page = request.args.get('page', 1, type=int)
    posts = ForumPost.query.order_by(ForumPost.date_posted.desc()).paginate(page=page, per_page=10)
    return render_template('forum.html', posts=posts)

@forum_bp.route('/post/<int:post_id>')
def view_post(post_id):
    """View a forum post"""
    post = ForumPost.query.get_or_404(post_id)
    post.views += 1
    db.session.commit()
    return render_template('forum_post.html', post=post)

@forum_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create_post():
    """Create a forum post"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        category = request.form.get('category', 'General')
        
        if not title or not content:
            flash('Title and content are required!', 'danger')
            return redirect(url_for('forum.create_post'))
        
        post = ForumPost(
            title=title,
            content=content,
            category=category,
            author_id=current_user.id
        )
        db.session.add(post)
        db.session.commit()
        
        flash('Post created successfully!', 'success')
        return redirect(url_for('forum.view_post', post_id=post.id))
    
    return render_template('create_forum_post.html')

@forum_bp.route('/post/<int:post_id>/reply', methods=['POST'])
@login_required
def reply_post(post_id):
    """Reply to a forum post"""
    post = ForumPost.query.get_or_404(post_id)
    content = request.form.get('content')
    
    if not content:
        flash('Reply content is required!', 'danger')
        return redirect(url_for('forum.view_post', post_id=post_id))
    
    reply = ForumReply(
        content=content,
        post_id=post_id,
        author_id=current_user.id
    )
    db.session.add(reply)
    db.session.commit()
    
    flash('Reply posted successfully!', 'success')
    return redirect(url_for('forum.view_post', post_id=post_id))
