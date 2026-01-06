from flask import app, render_template, flash, request, redirect, url_for ,Blueprint, jsonify , session
from models.models import Note, User, db
from flask_login import LoginManager, login_user, logout_user, login_required, current_user


users_bp = Blueprint('users', __name__)


@users_bp.route('/home', methods=['GET'])
def home():
    return render_template('home.html')

@users_bp.route('/profile/<string:username>')
def profile(username):
    user = User.query.filter_by(username=username).first()
    if user is None:
        return jsonify(message="User not found"), 404
    return render_template('profile.html', user=user)


@users_bp.route('/panel', methods=['GET', 'POST'])
def home_panel():
    
    #if "username" not in session:
    
    if not current_user.is_authenticated:
        
        return redirect( url_for('users.user_login') )
    
    notes = Note.query.order_by(Note.created_at.asc()).all()
    return render_template('home.html', notes=notes)


@users_bp.route('/register', methods=['GET', 'POST'])

def register():
    if request.method == 'POST':
        username = request.form.get('username', 'Guest')
        email = request.form.get('email', 'Guest@example.com')
        phone_number = request.form.get('phone_number', None)
        password_hash = request.form.get('password', 'default_hash')
        is_admin = False
        new_user = User(
            username=username,
            email=email,
            phone_number=phone_number,
            password_hash=password_hash,
            is_admin=is_admin
        )
        
        db.session.add(new_user)
        db.session.commit()
        db.session.refresh(new_user)    
        #return jsonify(message="User registered successfully", user_id=new_user.user_id), 201
        return redirect(url_for('users.user_login', role='user', name=username))
    
    return render_template('register.html')

@users_bp.route('/login', methods=['GET', 'POST']) 
def user_login():
    
    if request.method == 'POST':
        username = request.form.get('username', 'Guest')
        password = request.form.get('password', 'default_hash')
        
        invalid_attempts = session.get('invalid_attempts', 0)
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.password_hash == password:
            #return jsonify(message="Login successful", user_id=user.user_id), 200
            session.pop('invalid_attempts', None)  # Reset counter on success
            flash('Login successful!', 'success')
            
            # Store user info in session
            # session['username'] = username
            # session['user_id'] = user.user_id
            login_user(user)  # Flask-Login handles the session
            
            
            if user.is_admin:
                #session['is_admin'] = True
                return redirect(url_for('users.home_panel'))  # Admin panel
            else:
                return redirect(url_for('users.profile', username=username))  # User profile
           
        else:
            
            # Failure: increment counter
            invalid_attempts += 1
            session['invalid_attempts'] = invalid_attempts  # Store in session
            
            fail_message = f"Invalid credentials, Please Try Again (Attempt {invalid_attempts})"
            flash(fail_message, 'error')
            
            return redirect(url_for('users.user_login'))
        
    
    return render_template('login.html')
    
@users_bp.route('/logout')
def logout():
    #session.clear()
    flash('You have been logged out.', 'info')
    logout_user()  # Flask-Login clears the session
    return redirect(url_for('index'))  #index page
  