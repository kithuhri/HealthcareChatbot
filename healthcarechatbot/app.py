"""
AI-Powered Healthcare Chatbot
Main Flask Application
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from functools import wraps
from chatbot.nlp import process_user_query
from chatbot.database import (
    init_database, register_user, login_user, get_user,
    save_chat_message, get_chat_history, clear_chat_history,
    add_medicine_reminder, get_medicine_reminders, delete_medicine_reminder,
    save_bmi_record, get_bmi_records
)
import os
from datetime import datetime

# Initialize Flask application
app = Flask(__name__)
app.secret_key = 'healthcare_chatbot_secret_key_2024'

# Configuration
app.config['SESSION_TYPE'] = 'filesystem'

# Initialize database on startup
init_database()

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== Authentication Routes ====================

@app.route('/')
def index():
    """Home/Dashboard route"""
    if 'user_id' in session:
        return redirect(url_for('chat'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login route"""
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        success, user_id, name = login_user(email, password)
        
        if success:
            session['user_id'] = user_id
            session['user_name'] = name
            return redirect(url_for('chat'))
        else:
            return render_template('login.html', error='Invalid email or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration route"""
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not all([name, email, password, confirm_password]):
            return render_template('register.html', error='All fields are required')
        
        if password != confirm_password:
            return render_template('register.html', error='Passwords do not match')
        
        if len(password) < 6:
            return render_template('register.html', error='Password must be at least 6 characters')
        
        # Register user
        success, message = register_user(name, email, password)
        
        if success:
            return render_template('register.html', success='Registration successful! Please login.')
        else:
            return render_template('register.html', error=message)
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """User logout route"""
    session.clear()
    return redirect(url_for('login'))

# ==================== Chat Routes ====================

@app.route('/chat')
@login_required
def chat():
    """Chat interface route"""
    user = get_user(session['user_id'])
    chat_history = get_chat_history(session['user_id'])
    return render_template('index.html', user=user, chat_history=chat_history)

@app.route('/api/chat', methods=['POST'])
@login_required
def api_chat():
    """API endpoint for chatbot responses"""
    try:
        data = request.json
        user_query = data.get('message', '').strip()
        
        if not user_query:
            return jsonify({'error': 'Empty message'}), 400
        
        # Limit message length
        if len(user_query) > 1000:
            user_query = user_query[:1000]
        
        # Process query using NLP
        bot_response = process_user_query(user_query)
        
        # Save to chat history
        save_chat_message(session['user_id'], user_query, bot_response)
        
        return jsonify({
            'success': True,
            'response': bot_response,
            'timestamp': datetime.now().strftime('%H:%M:%S')
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history', methods=['GET'])
@login_required
def api_history():
    """API endpoint to get chat history"""
    try:
        limit = request.args.get('limit', 50, type=int)
        history = get_chat_history(session['user_id'], limit)
        return jsonify({'success': True, 'history': history})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history/clear', methods=['POST'])
@login_required
def api_clear_history():
    """API endpoint to clear chat history"""
    try:
        success = clear_chat_history(session['user_id'])
        if success:
            return jsonify({'success': True, 'message': 'Chat history cleared'})
        else:
            return jsonify({'error': 'Failed to clear history'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== Medicine Reminder Routes ====================

@app.route('/reminders')
@login_required
def reminders():
    """Medicine reminders page"""
    user = get_user(session['user_id'])
    reminders = get_medicine_reminders(session['user_id'])
    return render_template('reminder.html', user=user, reminders=reminders)

@app.route('/api/reminders/add', methods=['POST'])
@login_required
def api_add_reminder():
    """API endpoint to add medicine reminder"""
    try:
        data = request.json
        medicine_name = data.get('medicine_name', '').strip()
        reminder_time = data.get('reminder_time', '').strip()
        dosage = data.get('dosage', '').strip()
        notes = data.get('notes', '').strip()
        
        if not medicine_name or not reminder_time:
            return jsonify({'error': 'Medicine name and time are required'}), 400
        
        success, message = add_medicine_reminder(
            session['user_id'],
            medicine_name,
            reminder_time,
            dosage,
            notes
        )
        
        if success:
            return jsonify({'success': True, 'message': message})
        else:
            return jsonify({'error': message}), 500
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reminders/get', methods=['GET'])
@login_required
def api_get_reminders():
    """API endpoint to get all reminders"""
    try:
        reminders = get_medicine_reminders(session['user_id'])
        return jsonify({'success': True, 'reminders': reminders})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reminders/delete/<int:reminder_id>', methods=['DELETE'])
@login_required
def api_delete_reminder(reminder_id):
    """API endpoint to delete reminder"""
    try:
        success = delete_medicine_reminder(reminder_id, session['user_id'])
        if success:
            return jsonify({'success': True, 'message': 'Reminder deleted'})
        else:
            return jsonify({'error': 'Failed to delete reminder'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== BMI Calculator Routes ====================

@app.route('/bmi')
@login_required
def bmi_calculator():
    """BMI calculator page"""
    user = get_user(session['user_id'])
    bmi_records = get_bmi_records(session['user_id'])
    return render_template('index.html', user=user, show_bmi=True, bmi_records=bmi_records)

@app.route('/api/bmi/calculate', methods=['POST'])
@login_required
def api_calculate_bmi():
    """API endpoint for BMI calculation"""
    try:
        data = request.json
        weight = float(data.get('weight', 0))
        height = float(data.get('height', 0))
        
        if weight <= 0 or height <= 0:
            return jsonify({'error': 'Invalid weight or height'}), 400
        
        from chatbot.healthcare_data import calculate_bmi
        bmi, category, advice = calculate_bmi(weight, height)
        
        if bmi:
            # Save record
            save_bmi_record(session['user_id'], weight, height, bmi, category)
            
            return jsonify({
                'success': True,
                'bmi': bmi,
                'category': category,
                'advice': advice
            })
        else:
            return jsonify({'error': category}), 400
    
    except ValueError:
        return jsonify({'error': 'Invalid weight or height values'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bmi/history', methods=['GET'])
@login_required
def api_bmi_history():
    """API endpoint to get BMI history"""
    try:
        records = get_bmi_records(session['user_id'])
        return jsonify({'success': True, 'records': records})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== Error Handlers ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

# ==================== Health Check Route ====================

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Healthcare Chatbot is running'}), 200

# ==================== Main Execution ====================

if __name__ == '__main__':
    print("=" * 60)
    print("🏥 AI-Powered Healthcare Chatbot")
    print("=" * 60)
    print("Starting Flask server...")
    print("Open your browser and navigate to: http://127.0.0.1:5000")
    print("=" * 60)
    
    # Run Flask app
    app.run(debug=True, host='127.0.0.1', port=5000)
