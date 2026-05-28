from datetime import datetime
from database import db

class Todo(db.Model):
    """
    Todo model representing a single todo item.
    
    Attributes:
        id: Unique identifier (auto-generated)
        title: Todo title (required, max 200 characters)
        description: Optional detailed description
        completed: Boolean flag for completion status (default: False)
        created_at: Timestamp of creation (auto-generated)
    """
    __tablename__ = 'todos'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        """
        Convert Todo object to dictionary for JSON serialization.
        
        Returns:
            dict: Dictionary representation of the Todo
        """
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'completed': self.completed,
            'created_at': self.created_at.isoformat() + 'Z'
        }
    
    def __repr__(self):
        """String representation of Todo object."""
        return f'<Todo {self.id}: {self.title}>'
