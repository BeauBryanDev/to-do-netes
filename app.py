from flask import Flask , render_template, redirect, url_for, request, jsonify
from datetime import datetime
from config import Config
from models.models import Note, User, db
from routers.notes import notes_bp
from routers.users import users_bp

app =  Flask(__name__)

app.register_blueprint(notes_bp, url_prefix='/notes')
app.register_blueprint(users_bp, url_prefix='/users')
app.config.from_object( Config )

db.init_app(app )


# Home route — root of the app
@app.route('/')
def home(): 
    notes = Note.query.order_by(Note.created_at.desc()).all()
    return render_template('home.html', notes=notes)


@app.route('/about')
def about():
    return jsonify(message="This is a simple Flask application to take notes .")


# in app.py, replace the old login block with:
@app.route('/login')
def login_redirect():
    """Redirect to users.login for consistency"""
    return redirect(url_for('users.login'))


@app.route('/time')
def get_current_time():
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    return jsonify(current_time=current_time)


if __name__ == '__main__':
    
    with app.app_context():
        db.create_all()
   
    
    app.run(debug=True)
    
    
    


# run this  app with the command: python app.py
# flask run -h localhost -p 5000 --debugger    app.run(debug=True)    app.run(debug=True)
