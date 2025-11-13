from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from models import db, Consultant
import os
from werkzeug.utils import secure_filename

# Simple upload helpers (mirrors admin upload behavior)
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
UPLOAD_RELATIVE_DIR = os.path.join('static', 'images', 'uploads')
UPLOAD_DIR = os.path.join(PROJECT_ROOT, UPLOAD_RELATIVE_DIR)
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_image_file(file_storage):
    if not file_storage or file_storage.filename == '':
        return None
    if not allowed_file(file_storage.filename):
        return None
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    filename = secure_filename(file_storage.filename)
    import time
    filename = f"{int(time.time())}_{filename}"
    dest_path = os.path.join(UPLOAD_DIR, filename)
    file_storage.save(dest_path)
    return '/' + os.path.join(UPLOAD_RELATIVE_DIR.replace('\\', '/'), filename)

consultant_bp = Blueprint('consultant', __name__, url_prefix='/consultants')

@consultant_bp.route('/')
def consultants():
    """View all consultants"""
    page = request.args.get('page', 1, type=int)
    consultants = Consultant.query.paginate(page=page, per_page=12)
    return render_template('consultant.html', consultants=consultants)

@consultant_bp.route('/<int:consultant_id>')
def view_consultant(consultant_id):
    """View consultant profile"""
    consultant = Consultant.query.get_or_404(consultant_id)
    return render_template('consultant_profile.html', consultant=consultant)

@consultant_bp.route('/become-consultant', methods=['GET', 'POST'])
@login_required
def become_consultant():
    """Register as consultant"""
    if current_user.consultant_profile:
        flash('You are already a consultant!', 'info')
        return redirect(url_for('consultant.view_consultant', consultant_id=current_user.consultant_profile.id))
    
    if request.method == 'POST':
        specialization = request.form.get('specialization')
        experience_years = request.form.get('experience_years', 0)
        consultation_fee = request.form.get('consultation_fee', 0)
        availability = request.form.get('availability')
        
        try:
            consultant = Consultant(
                user_id=current_user.id,
                specialization=specialization,
                experience_years=int(experience_years),
                consultation_fee=float(consultation_fee),
                availability=availability
            )
            db.session.add(consultant)
            db.session.commit()
            # mark user as consultant
            current_user.is_consultant = True
            db.session.commit()
            
            flash('You are now registered as a consultant!', 'success')
            return redirect(url_for('consultant.view_consultant', consultant_id=consultant.id))
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')
    
    return render_template('become_consultant.html')


@consultant_bp.route('/edit', methods=['GET', 'POST'])
@login_required
def edit_my_consultant_profile():
    """Allow the logged-in consultant to add or edit their consultant profile"""
    consultant = current_user.consultant_profile
    if not consultant:
        # Redirect to become_consultant if they don't have a profile yet
        flash('You do not have a consultant profile yet. Please register first.', 'info')
        return redirect(url_for('consultant.become_consultant'))

    if request.method == 'POST':
        try:
            consultant.specialization = request.form.get('specialization')
            consultant.experience_years = int(request.form.get('experience_years', 0))
            consultant.consultation_fee = float(request.form.get('consultation_fee', 0))
            consultant.bio = request.form.get('bio')
            consultant.availability = request.form.get('availability')

            # handle profile picture upload
            image_file = request.files.get('profile_picture')
            if image_file and image_file.filename:
                saved = save_image_file(image_file)
                if saved:
                    # save as user's profile picture (relationship: consultant.user)
                    consultant.user.profile_picture = saved

            db.session.commit()
            flash('Your consultant profile has been updated.', 'success')
            return redirect(url_for('consultant.view_consultant', consultant_id=consultant.id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating profile: {str(e)}', 'danger')

    return render_template('consultant_edit_self.html', consultant=consultant)
