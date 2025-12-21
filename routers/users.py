from flask import app, render_template, flash, request, redirect, url_for ,Blueprint, jsonify
from models.models import User, db

users_bp = Blueprint('users', __name__)

@users_bp.route('/profile/<string:username>')
def profile(username):
    user = User.query.filter_by(username=username).first()
    if user is None:
        return jsonify(message="User not found"), 404
    return render_template('profile.html', user=user)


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
        return redirect(url_for('users.login', role='user', name=username))
    
    return render_template('register.html')

@users_bp.route('/login', methods=['GET', 'POST']) 
def login():
    if request.method == 'POST':
        username = request.form.get('username', 'Guest')
        password = request.form.get('password', 'default_hash')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.password_hash == password:
            #return jsonify(message="Login successful", user_id=user.user_id), 200
            flash('Login successful!', 'success')
            return redirect(url_for('users.profile', username=username))    
        else:
            
            flash('Login Failed, Invalid credentials, Please Try Again', 'error')
            #return jsonify(message="Invalid credentials"), 401
            return redirect(url_for('users.login'))
        
    
    return render_template('login.html')
    
    