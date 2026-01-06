
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from config import Config
from flask_login import UserMixin  

db =  SQLAlchemy () 

class Note( db.Model )  :
    
    __tablename__ = "notes"
    
    note_id = db.Column( db.Integer, primary_key = True)
    title  =  db.Column( db.String( 100),  nullable=False )
    content = db.Column( db.Text  , nullable=False )
    created_at = db.Column( db.DateTime, default= datetime.utcnow, nullable=False )
    
    def __repr__(self):
        return f"<Note {self.note_id}: { self.title }>"
    
    

class User( UserMixin, db.Model ):
    __tablename__ = "users"
    
    user_id = db.Column( db.Integer, primary_key = True)
    username = db.Column( db.String( 50), unique=True, nullable=False )
    email = db.Column( db.String( 120), unique=True, nullable=False )
    phone_number = db.Column( db.String( 20), unique=True, nullable=True )
    password_hash = db.Column( db.String( 128), nullable=False )
    is_admin = db.Column( db.Boolean, default=False, nullable=False )
    created_at = db.Column( db.DateTime, default= datetime.utcnow, nullable=False )
    
    def __repr__(self):
        return f"<User {self.user_id}: { self.username }>"
    
    def get_id(self):
        return str(self.user_id)