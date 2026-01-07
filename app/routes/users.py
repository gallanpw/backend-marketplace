from flask import Blueprint, request, jsonify
from app.database import Database
from app.utils.helpers import Helper

users_bp = Blueprint('users', __name__, url_prefix='/api/users')

@users_bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        
        # Validation
        if not data: 
            return jsonify({'error':  'No data provided'}), 400
        
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '').strip()
        
        if not name or len(name) < 3:
            return jsonify({'error': 'Name must be at least 3 characters'}), 400
        
        if not email or '@' not in email:
            return jsonify({'error': 'Invalid email format'}), 400
        
        if not password or len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        # Check if email already exists
        existing_user = Database.execute_query(
            "SELECT id FROM users WHERE email = %s AND deleted_at IS NULL",
            (email,),
            fetch_one=True
        )
        
        if existing_user:
            return jsonify({'error': 'Email already registered'}), 409
        
        # Create new user
        user_id = Helper.generate_uuid()
        hashed_password = Helper.hash_password(password)
        
        query = """
            INSERT INTO users (id, name, email, password, is_active)
            VALUES (%s, %s, %s, %s, TRUE)
        """
        
        result = Database.execute_query(
            query,
            (user_id, name, email, hashed_password)
        )
        
        if result:
            return jsonify({
                'message': 'User registered successfully',
                'data': {
                    'id':  user_id,
                    'name': name,
                    'email': email
                }
            }), 201
        else:
            return jsonify({'error':  'Failed to register user'}), 500
    
    except Exception as e: 
        return jsonify({'error':  str(e)}), 500

@users_bp.route('/<user_id>', methods=['GET'])
def get_user(user_id):
    """Get user detail by ID"""
    try:
        query = """
            SELECT id, name, email, is_active, created_at, updated_at
            FROM users
            WHERE id = %s AND deleted_at IS NULL
        """
        
        user = Database.execute_query(
            query,
            (user_id,),
            fetch_one=True
        )
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'message': 'User found',
            'data': user
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@users_bp.route('/<user_id>', methods=['PUT', 'PATCH'])
def edit_user(user_id):
    """Edit user data"""
    try:
        data = request.get_json()
        
        if not data: 
            return jsonify({'error': 'No data provided'}), 400
        
        # Check if user exists
        existing_user = Database.execute_query(
            "SELECT id FROM users WHERE id = %s AND deleted_at IS NULL",
            (user_id,),
            fetch_one=True
        )
        
        if not existing_user:
            return jsonify({'error': 'User not found'}), 404
        
        # Prepare update fields
        updates = []
        args = []
        
        if 'name' in data:
            name = data['name'].strip()
            if len(name) < 3:
                return jsonify({'error': 'Name must be at least 3 characters'}), 400
            updates. append('name = %s')
            args.append(name)
        
        if 'email' in data:
            email = data['email'].strip()
            if '@' not in email:
                return jsonify({'error': 'Invalid email format'}), 400
            
            # Check if email already used by another user
            email_check = Database.execute_query(
                "SELECT id FROM users WHERE email = %s AND id != %s AND deleted_at IS NULL",
                (email, user_id),
                fetch_one=True
            )
            
            if email_check:
                return jsonify({'error': 'Email already in use'}), 409
            
            updates.append('email = %s')
            args.append(email)
        
        if 'password' in data:
            password = data['password'].strip()
            if len(password) < 6:
                return jsonify({'error': 'Password must be at least 6 characters'}), 400
            hashed_password = Helper.hash_password(password)
            updates. append('password = %s')
            args.append(hashed_password)
        
        if not updates:
            return jsonify({'error': 'No fields to update'}), 400
        
        # Execute update
        updates. append('updated_at = CURRENT_TIMESTAMP')
        args.append(user_id)
        
        query = f"UPDATE users SET {', '.join(updates)} WHERE id = %s"
        
        result = Database.execute_query(query, args)
        
        if result: 
            # Get updated user data
            updated_user = Database. execute_query(
                "SELECT id, name, email, is_active, created_at, updated_at FROM users WHERE id = %s",
                (user_id,),
                fetch_one=True
            )
            
            return jsonify({
                'message':  'User updated successfully',
                'data': updated_user
            }), 200
        else:
            return jsonify({'error':  'Failed to update user'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@users_bp. route('/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Soft delete user"""
    try: 
        # Check if user exists
        existing_user = Database.execute_query(
            "SELECT id FROM users WHERE id = %s AND deleted_at IS NULL",
            (user_id,),
            fetch_one=True
        )
        
        if not existing_user:
            return jsonify({'error': 'User not found'}), 404
        
        # Soft delete user
        query = """
            UPDATE users
            SET is_active = FALSE, deleted_at = CURRENT_TIMESTAMP, updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
        """
        
        result = Database.execute_query(query, (user_id,))
        
        if result:
            return jsonify({
                'message': 'User deleted successfully'
            }), 200
        else:
            return jsonify({'error': 'Failed to delete user'}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500