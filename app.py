from flask import Flask , render_template, redirect, url_for, request, jsonify, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime
from config import Config
from models.models import Note, User, db
from routers.notes import notes_bp
from routers.users import users_bp
from auth.routes import auto_bp


def create_app( config_class = Config ) :


    app =  Flask(__name__)

    app.config.from_object(config_class) 
    
    app.register_blueprint(notes_bp, url_prefix='/notes')
    app.register_blueprint(users_bp, url_prefix='/users')
    app.register_blueprint(auto_bp, url_prefix='/auto')
    app.config.from_object( Config )

    db.init_app(app )


    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    @login_manager.user_loader
    def load_user(user_id):
        """Load user by ID from the database."""
        return User.query.get(int(user_id))

    # Home route — root of the app
    @app.route('/')
    def index():
        return render_template('index.html')

    # User Route -User Home page
    @app.route('/home')
    def home(): 
        
        if "user" not in session:
            return redirect( url_for('users.user_login') )
        
        notes = Note.query.order_by(Note.created_at.desc()).all()
        return render_template('home.html', notes=notes)


    @app.route('/about')
    def about():
        return jsonify(message="This is a simple Flask application to take notes .")


    # in app.py, replace the old login block with:
    @app.route('/login')
    @login_required
    def login_redirect():
        """Redirect to users.login for consistency"""
        return redirect(url_for('users.user_login'))


    @app.route('/time')
    def get_current_time():
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        return jsonify(current_time=current_time)
    
    
    return app 

app = create_app()

if __name__ == '__main__':
    
    with app.app_context():
        db.create_all()

    
    app.run(debug=True)
    
        
        


# run this  app with the command: python app.py
# flask run -h localhost -p 5000 --debugger    app.run(debug=True)    app.run(debug=True)
