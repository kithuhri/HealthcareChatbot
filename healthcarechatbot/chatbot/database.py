"""
Database Module
Handles all database operations for the Healthcare Chatbot
"""

import sqlite3
from datetime import datetime
import os

DATABASE_PATH = "database.db"

def init_database():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Diseases table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS diseases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_name TEXT UNIQUE NOT NULL,
            symptoms TEXT,
            causes TEXT,
            precautions TEXT,
            treatments TEXT
        )
    ''')
    
    # Create MedicineReminders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS medicine_reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            medicine_name TEXT NOT NULL,
            reminder_time TEXT NOT NULL,
            dosage TEXT,
            notes TEXT,
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Create ChatHistory table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            user_query TEXT NOT NULL,
            bot_response TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Create BMI Records table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bmi_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            weight_kg REAL NOT NULL,
            height_cm REAL NOT NULL,
            bmi REAL NOT NULL,
            category TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    conn.commit()
    conn.close()

# User Management Functions
def register_user(name, email, password):
    """Register a new user"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO users (name, email, password)
            VALUES (?, ?, ?)
        ''', (name, email, password))
        conn.commit()
        conn.close()
        return True, "User registered successfully"
    except sqlite3.IntegrityError:
        return False, "Email already exists"
    except Exception as e:
        return False, str(e)

def login_user(email, password):
    """Verify user login credentials"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name FROM users WHERE email = ? AND password = ?', (email, password))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return True, user[0], user[1]  # user_id, name
        else:
            return False, None, None
    except Exception as e:
        return False, None, None

def get_user(user_id):
    """Get user information"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT id, name, email FROM users WHERE id = ?', (user_id,))
        user = cursor.fetchone()
        conn.close()
        
        if user:
            return {"id": user[0], "name": user[1], "email": user[2]}
        else:
            return None
    except Exception as e:
        return None

# Chat History Functions
def save_chat_message(user_id, user_query, bot_response):
    """Save chat message to database"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO chat_history (user_id, user_query, bot_response)
            VALUES (?, ?, ?)
        ''', (user_id, user_query, bot_response))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def get_chat_history(user_id, limit=50):
    """Retrieve chat history for a user"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT user_query, bot_response, timestamp FROM chat_history
            WHERE user_id = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (user_id, limit))
        
        history = cursor.fetchall()
        conn.close()
        
        return [{"query": h[0], "response": h[1], "timestamp": h[2]} for h in reversed(history)]
    except Exception as e:
        return []

def clear_chat_history(user_id):
    """Clear chat history for a user"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM chat_history WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

# Medicine Reminder Functions
def add_medicine_reminder(user_id, medicine_name, reminder_time, dosage="", notes=""):
    """Add a medicine reminder"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO medicine_reminders (user_id, medicine_name, reminder_time, dosage, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, medicine_name, reminder_time, dosage, notes))
        conn.commit()
        conn.close()
        return True, "Reminder added successfully"
    except Exception as e:
        return False, str(e)

def get_medicine_reminders(user_id):
    """Get all medicine reminders for a user"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, medicine_name, reminder_time, dosage, notes, is_active, created_at
            FROM medicine_reminders
            WHERE user_id = ?
            ORDER BY created_at DESC
        ''', (user_id,))
        
        reminders = cursor.fetchall()
        conn.close()
        
        return [
            {
                "id": r[0],
                "medicine": r[1],
                "time": r[2],
                "dosage": r[3],
                "notes": r[4],
                "active": r[5],
                "created": r[6]
            } for r in reminders
        ]
    except Exception as e:
        return []

def delete_medicine_reminder(reminder_id, user_id):
    """Delete a medicine reminder"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM medicine_reminders
            WHERE id = ? AND user_id = ?
        ''', (reminder_id, user_id))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

# BMI Records Functions
def save_bmi_record(user_id, weight_kg, height_cm, bmi, category):
    """Save BMI record"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO bmi_records (user_id, weight_kg, height_cm, bmi, category)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, weight_kg, height_cm, bmi, category))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        return False

def get_bmi_records(user_id, limit=10):
    """Get BMI records for a user"""
    try:
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT weight_kg, height_cm, bmi, category, timestamp
            FROM bmi_records
            WHERE user_id = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (user_id, limit))
        
        records = cursor.fetchall()
        conn.close()
        
        return [
            {
                "weight": r[0],
                "height": r[1],
                "bmi": r[2],
                "category": r[3],
                "timestamp": r[4]
            } for r in reversed(records)
        ]
    except Exception as e:
        return []
