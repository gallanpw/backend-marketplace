import uuid
import bcrypt
from datetime import datetime

class Helper:
    """Helper functions"""
    
    @staticmethod
    def generate_uuid():
        """Generate UUID v4"""
        return str(uuid.uuid4())
    
    @staticmethod
    def hash_password(password):
        """Hash password using bcrypt"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    @staticmethod
    def verify_password(password, hashed_password):
        """Verify password with hashed password"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    
    @staticmethod
    def get_current_timestamp():
        """Get current timestamp"""
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')