from flask import blueprints , render_template, request, redirect, url_for

auto_bp = blueprints.Blueprint('auto', __name__)    

@auto_bp.route('/', methods=['GET', 'POST'])
def auto_route():
    return "This is the auto route"

@auto_bp.route('/login', methods=['GET', 'POST'])
def login():
    
    if request.method == 'POST':    
        # I have a method user_login in users.py
        return redirect(url_for('users.user_login'))
    
