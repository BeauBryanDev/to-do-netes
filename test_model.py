import unittest
from app import app, db
from models.models import Note 


class TestNote( unittest.TestCase ) :
    
    
    def setUp(  self ) : 
        
        """Set up the test client and database"""
        self.app = app
        self.app.config[ 'TESTING'] = True
        self.app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///memory'
        self.client = self.app.test_client()
        
        with self.app.app_context() :
            
            db.drop_all()
            db.create_all()
        
        
    def tearDown(self) :
        
        with self.app.app_context():
            
            db.session.remove()
            
            db.drop_all()
            
    def test_create_note( self ) :
        
        with self.app.app_context():
            test_note = Note(title="Note Title", content="Note Content over here")
            db.session.add(test_note)
            db.session.commit()
            
            retrieved_note = Note.query.first()
            
            self.assertEqual(retrieved_note.title, "Note Title")
            self.assertEqual(retrieved_note.content, "Note Content over here")  # ✅ Fixed typo



if __name__ == '__main__':
    unittest.main()
    
    