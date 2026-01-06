from flask import app, flash, render_template, request, redirect, url_for ,Blueprint, jsonify
from models.models import Note, db

notes_bp = Blueprint('notes', __name__)



@notes_bp.route('/homepage/<string:role>/<string:name>')

def homepage(role ,name):
    
    roles = ['admin', 'user', 'guest']
    
    if role not in roles:
        
        return jsonify(message="Invalid role"), 400
    
    return render_template('home.html', role=role, name=name)


@notes_bp.route('/notes/<string:note_id>')
def get_note(note_id):
    # For demonstration, returning a mock note
    mock_note = {
        "id": note_id,
        "title": "Sample Note",
        "content": "This is a sample note content."
    }
    return jsonify(note=mock_note)


@notes_bp.route('/confirmation', methods=['GET', 'POST'])
def confirmation():
    
    note_id = request.args.get('note_id')
    
    if note_id:
        
        note = Note.query.get(note_id)
        
        if note is None:
            
            return render_template('confirmation.html', message="Note not found")
        
        return render_template('confirmation.html', note=note)

    # fallback when a message is passed
    
    message = request.args.get('note', "It does not found any Note here")
    
    return render_template('confirmation.html', message=message)

@notes_bp.route('/view-note/<int:note_id>')
def view_note(note_id):
    note = Note.query.get_or_404(note_id)
    return render_template('view-note.html', note=note)

@notes_bp.route('/create-note/', methods=['GET', 'POST'])
def create_note():
    
    if request.method == 'POST':
        title = request.form.get('title', 'Untitled')
        content = request.form.get('content', 'No content')
        # Here you would typically save the note to a database
        
        if  not len( title.strip() ) > 10:
            
            flash( "Note Title must be over 10 chars", "error")
            return render_template('create-note.html')
        
        if not len(  content.strip() )  >= 200 :
            
            flash( "Note Content must be over 200 chars", "error")
            return render_template('create-note.html')
            
        
        new_note = Note(title=title, content=content)
        db.session.add(new_note)
        db.session.commit()
        db.session.refresh(new_note)
        flash('Note created successfully!', 'success')
        
        return redirect(url_for("notes.confirmation", note_id=new_note.note_id))
    
    return render_template('create-note.html')


@notes_bp.route('/edit-note/<int:note_id>', methods=['GET', 'POST'])
    # Edit an existing note
def edit_note(note_id):
    note = Note.query.get_or_404(note_id)
    if request.method == 'POST':
        title = request.form.get('title', 'Untitled')
        content = request.form.get('content', 'No content') 
        note.title = title
        note.content = content
        db.session.commit()

        return redirect(url_for("notes.confirmation", note_id=note.note_id))

    return render_template('edit-note.html', note=note)

@notes_bp.route('/delete-note/<int:note_id>', methods=['POST'])
def delete_note(note_id):
    note = Note.query.get_or_404(note_id)
    db.session.delete(note)
    db.session.commit()
    return redirect(url_for('home'))


@notes_bp.route('/delete-note-warning/<int:note_id>', methods=['GET', 'POST'])
def delete_note_warning(note_id):
    note_to_deleted = Note.query.get_or_404(note_id)
    return render_template('delete_note_warning.html', note=note_to_deleted)


