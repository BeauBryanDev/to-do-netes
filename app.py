from flask import Flask, jsonify, request ,render_template , redirect, url_for
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import os 

DB_FILE_PATH =  os.path.join(
    
    os.path.dirname(__file__),
    "notes.sqlite"
)

app =  Flask(__name__)


app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_FILE_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db =  SQLAlchemy( app )


class Note( db.Model )  :
    
    __tablename__ = "notes"
    
    note_id = db.Column( db.Integer, primary_key = True)
    title  =  db.Column( db.String( 100),  nullable=False )
    content = db.Column( db.Text  , nullable=False )
    created_at = db.Column( db.DateTime, default= datetime.utcnow, nullable=False )
    
    def __repr__(self):
        return f"<Note {self.note_id}: { self.title }>"
    
    
    
#db.init_app(app )

@app.route('/')

def home():
    
    notes =  Note.query.all()
    
    notes_date = [ note.created_at.strftime("%Y-%m-%d %H:%M:%S")   for note in notes ]
    notes_list = [ f"{note.note_id}: {note.title} - {note.content} (Created at: {note.created_at})" for note in notes ] 
    
    print( notes_list   )
    print( "------------------"   )
    print( notes_date   )
    return render_template( 'home.html',
                           
                            notes = notes_list,
                            notes_date = notes_date
                            
                           )

@app.route('/homepage/<string:role>/<string:name>')

def homepage(role ,name):
    
    roles = ['admin', 'user', 'guest']
    
    if role not in roles:
        
        return jsonify(message="Invalid role"), 400
    
    return render_template('home.html', role=role, name=name)

@app.route('/about')
def about():
    return jsonify(message="This is a simple Flask application to take notes .")


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        return do_the_login()
    else:
        return show_the_login_form()
    
def do_the_login():
    return jsonify(message="Logging in..."), 201

def show_the_login_form():
    return jsonify(message="Please provide your login details.")


@app.route('/time')
def get_current_time():
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    return jsonify(current_time=current_time)


@app.route('/notes/<string:note_id>')
def get_note(note_id):
    # For demonstration, returning a mock note
    mock_note = {
        "id": note_id,
        "title": "Sample Note",
        "content": "This is a sample note content."
    }
    return jsonify(note=mock_note)

@app.route('/webpage') 
def render_webpage():
    titulo = "Tiny-notes"
    # Ensure mock_page.html is placed inside a 'templates' directory.
    # Provide HTML content to be displayed in the template.
    contenido = "This is a simple note-taking application."
    return render_template('mock_page.html', titulo=titulo, contenido=contenido)


@app.route('/confirmation', methods= ['GET', 'POST']) 
def confirmation():

    print( request)
    note = request.args.get( 'note', "It does not found any Note here")
    return render_template('confirmation.html', note=note)

@app.route('/create-note/', methods=['GET', 'POST'])
def create_note():
    
    if request.method == 'POST':
        title = request.form.get('title', 'Untitled')
        content = request.form.get('content', 'No content')
        # Here you would typically save the note to a database
        
        new_note = Note(title=title, content=content)
        db.session.add(new_note)
        db.session.commit()
        db.session.refresh(new_note)
        
        return redirect( 
                        url_for("confirmation", note=new_note)
                        )
    return render_template('create-note.html')


if __name__ == '__main__':
    
    with app.app_context():
        db.create_all()
   
    
    app.run(debug=True)
    
    
    


# run this  app with the command: python app.py
# flask run -h localhost -p 5000 --debugger    app.run(debug=True)    app.run(debug=True)
