import hashlib
import sqlite3
from database import get_connection

def hash_password(password):
    """Hash a password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def user_exists(username):
    """Check if a username already exists in the database"""
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute("SELECT username FROM users WHERE username=?", (username,))
            user = cursor.fetchone()
            return user is not None
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False

def register_user(username, password):
    """Register a new user with hashed password"""
    if not username or not password:
        return False, "Username and password are required"
    
    if len(username) < 3:
        return False, "Username must be at least 3 characters long"
    
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            # Check if user already exists
            if user_exists(username):
                return False, "Username already exists"
            
            # Hash the password before storing
            hashed_password = hash_password(password)
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
            conn.commit()
            return True, "Registration successful"
        except sqlite3.IntegrityError:
            return False, "Username already exists"
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False, "Registration failed due to database error"

def login_user(username, password):
    """Authenticate a user with username and password"""
    if not username or not password:
        return False, "Username and password are required"
    
    with get_connection() as conn:
        cursor = conn.cursor()
        try:
            # Hash the password for comparison
            hashed_password = hash_password(password)
            cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hashed_password))
            user = cursor.fetchone()
            if user:
                return True, "Login successful"
            else:
                return False, "Invalid username or password"
        except sqlite3.Error as e:
            print(f"Database error: {e}")
            return False, "Login failed due to database error"
