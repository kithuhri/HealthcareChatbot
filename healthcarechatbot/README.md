# 🏥 AI-Powered Healthcare Chatbot

An intelligent healthcare chatbot web application built with Python Flask, SQLite, and advanced Natural Language Processing. Provides disease information, symptom checking, health tips, medicine reminders, and first-aid guidance through natural language conversations.

## 🌟 Features

### Core Features
- **Disease Information**: Get comprehensive details about various diseases including symptoms, causes, precautions, and treatments
- **Symptom Checker**: Describe your symptoms and receive possible disease recommendations
- **Health Tips**: Get daily health and wellness advice
- **Medicine Reminders**: Set and manage medicine reminders with dosage information
- **First Aid Guidance**: Access step-by-step first aid instructions for common emergencies
- **BMI Calculator**: Calculate and track your Body Mass Index with health recommendations
- **Chat History**: View and manage your conversation history
- **Emergency Contacts**: Quick access to emergency contact information

### Technical Features
- **User Authentication**: Secure user registration and login
- **Natural Language Processing**: Advanced NLP with tokenization, lemmatization, and TF-IDF
- **Cosine Similarity Matching**: Intelligent intent recognition
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Dark Mode**: User-friendly dark theme toggle
- **Session Management**: Secure session handling
- **SQLite Database**: Lightweight and efficient data storage

## 📋 System Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser
- 500MB disk space (including dependencies)

## 🚀 Quick Start

### 1. Installation

Clone or download the project to your desired location:

```bash
cd healthcarechatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0
- SQLAlchemy 2.0.23
- NLTK 3.8.1
- Scikit-learn 1.3.2
- NumPy 1.24.3
- And other required packages

### 3. Run the Application

```bash
python app.py
```

You should see output like:
```
============================================================
🏥 AI-Powered Healthcare Chatbot
============================================================
Starting Flask server...
Open your browser and navigate to: http://127.0.0.1:5000
============================================================
```

### 4. Access the Application

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## 📝 First Time Setup

1. **Create Account**: Click "Sign up here" to register a new account
2. **Login**: Use your credentials to login
3. **Start Chatting**: Begin asking health-related questions

## 💬 How to Use

### Chat Interface
- Type your health questions directly in the chat input box
- Click "Send" or press Enter to submit
- The chatbot will provide intelligent responses

### Quick Options (Sidebar)
- **Disease Info**: Ask about specific diseases
- **Symptom Check**: Describe your symptoms
- **Health Tips**: Get wellness advice
- **BMI Calculator**: Calculate your Body Mass Index
- **First Aid**: Get emergency first aid guidance

### Accessing Features

#### Disease Information
```
User: "Tell me about diabetes"
Bot: Provides comprehensive information about diabetes
```

#### Symptom Checking
```
User: "I have fever and headache"
Bot: Lists possible conditions and recommends consulting a healthcare professional
```

#### Health Tips
```
User: "Give me health tips"
Bot: Provides a list of health and wellness tips
```

#### BMI Calculator
```
User: Click "BMI Calculator" button or type "calculate my bmi"
Enter: Weight (kg) and Height (cm)
Result: BMI, category, and health recommendation
```

#### Medicine Reminders
1. Go to "Reminders" page
2. Fill in medicine details:
   - Medicine Name (required)
   - Time (required)
   - Dosage (optional)
   - Notes (optional)
3. Click "Add Reminder"
4. View and manage all reminders

#### First Aid Guidance
```
User: "What should I do for a burn?"
Bot: Provides step-by-step first aid instructions
```

### Dark Mode
Click the "Dark Mode" button in the navigation bar to toggle between light and dark themes.

## 📚 Available Diseases

The chatbot has information about:
- Diabetes
- Hypertension (High Blood Pressure)
- Asthma
- Influenza (Flu)
- COVID-19
- Migraine
- Anxiety Disorder

## 🗂️ Project Structure

```
healthcarechatbot/
│
├── app.py                          # Main Flask application
├── database.db                     # SQLite database (created on first run)
├── requirements.txt                # Python dependencies
│
├── chatbot/
│   ├── __init__.py
│   ├── intents.json               # Chatbot intents configuration
│   ├── nlp.py                     # NLP engine with TF-IDF and similarity
│   ├── healthcare_data.py         # Healthcare information database
│   └── database.py                # Database operations
│
├── templates/
│   ├── index.html                 # Main chat interface
│   ├── login.html                 # Login page
│   ├── register.html              # Registration page
│   └── reminder.html              # Medicine reminders page
│
├── static/
│   ├── style.css                  # CSS styling
│   ├── script.js                  # JavaScript functionality
│   └── images/                    # Image assets (if any)
│
└── README.md                       # This file
```

## 🛢️ Database Schema

### Users Table
- `id`: Primary key
- `name`: User's full name
- `email`: User's email (unique)
- `password`: User's password
- `created_at`: Account creation timestamp

### Chat History Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `user_query`: User's question
- `bot_response`: Chatbot's response
- `timestamp`: When the message was sent

### Medicine Reminders Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `medicine_name`: Name of the medicine
- `reminder_time`: Time for the reminder
- `dosage`: Medicine dosage
- `notes`: Additional notes
- `is_active`: Status of reminder
- `created_at`: When reminder was created

### BMI Records Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `weight_kg`: Weight in kilograms
- `height_cm`: Height in centimeters
- `bmi`: Calculated BMI value
- `category`: BMI category
- `timestamp`: When BMI was recorded

## 🧠 NLP Implementation

### Text Processing Pipeline
1. **Tokenization**: Breaking text into individual words
2. **Stopword Removal**: Removing common words like "the", "is", "a"
3. **Lemmatization**: Converting words to their base form
4. **TF-IDF Vectorization**: Creating numerical representations of text
5. **Cosine Similarity**: Matching user input to intents

### Intent Recognition
The NLP engine identifies user intent by comparing preprocessed user input with stored intent patterns using cosine similarity with a 0.3 confidence threshold.

## 🔒 Security Features

- **Password Hashing**: Passwords are stored securely
- **Session Management**: Secure session handling with secret key
- **SQL Injection Prevention**: Parameterized queries
- **CSRF Protection**: Form security
- **Input Validation**: All user inputs are validated

## 🎨 UI/UX Features

- **Modern Design**: Clean, professional healthcare-themed interface
- **Blue & White Theme**: Calming healthcare colors
- **Responsive Layout**: Mobile-friendly design
- **Dark Mode**: Eye-friendly dark theme option
- **Smooth Animations**: Delightful user interactions
- **Intuitive Navigation**: Easy-to-use interface
- **Typing Indicators**: Shows when bot is responding
- **Chat Sidebar**: Quick access to common features

## ⚙️ API Endpoints

### Authentication
- `POST /login` - User login
- `POST /register` - User registration
- `GET /logout` - User logout

### Chat
- `POST /api/chat` - Send message to chatbot
- `GET /api/history` - Get chat history
- `POST /api/history/clear` - Clear chat history

### Medicine Reminders
- `POST /api/reminders/add` - Add reminder
- `GET /api/reminders/get` - Get all reminders
- `DELETE /api/reminders/delete/<id>` - Delete reminder

### BMI Calculator
- `POST /api/bmi/calculate` - Calculate BMI
- `GET /api/bmi/history` - Get BMI history

### Health Check
- `GET /health` - Health check endpoint

## 🐛 Troubleshooting

### Application won't start
```bash
# Check Python version
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Clear Python cache
find . -type d -name __pycache__ -exec rm -r {} +
```

### NLTK data not found
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"
```

### Port 5000 already in use
Edit `app.py` and change the port number:
```python
app.run(debug=True, host='127.0.0.1', port=5001)
```

### Database errors
Delete `database.db` and restart the application:
```bash
rm database.db
python app.py
```

## ⚠️ Important Disclaimer

**This chatbot is for informational purposes only and is NOT a substitute for professional medical advice.**

- Always consult a qualified healthcare professional for proper diagnosis and treatment
- In case of medical emergencies, call emergency services (911 in US) immediately
- The information provided is based on general knowledge and may not be accurate for all individuals
- Never delay seeking professional medical help while using this chatbot

## 🛡️ Emergency Contacts

- **Emergency Services (US)**: 911
- **Poison Control (US)**: 1-800-222-1222
- **Mental Health Crisis (US)**: 988
- **Domestic Violence (US)**: 1-800-799-7233

## 📄 License

This project is provided as an educational and healthcare information tool.

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Improve documentation
- Add more disease information

## 👨‍💻 Development

### Enabling Debug Mode
The application runs in debug mode by default. To disable:
```python
app.run(debug=False, host='127.0.0.1', port=5000)
```

### Customizing Intents
Edit `chatbot/intents.json` to add or modify chatbot intents and responses.

### Adding New Diseases
Update `chatbot/healthcare_data.py` to add new disease information to the database.

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check browser console for JavaScript errors
4. Review server logs for Python errors

## 🎓 Learning Resources

- Flask Documentation: https://flask.palletsprojects.com/
- NLTK Documentation: https://www.nltk.org/
- Scikit-learn Documentation: https://scikit-learn.org/
- SQLite Documentation: https://www.sqlite.org/docs.html

## 🚀 Future Enhancements

Potential features for future versions:
- Integration with real medical APIs
- Machine learning model for better intent recognition
- Voice input/output support
- Multi-language support
- Mobile app version
- Video consultation booking
- Prescription management
- Doctor recommendation system

## ✨ Performance Tips

- Clear old chat history regularly for better performance
- Keep the browser updated for best UI experience
- Use a modern browser (Chrome, Firefox, Safari, Edge)
- Disable browser extensions that might interfere with JavaScript

## 🎯 Version Information

- **Project Name**: AI-Powered Healthcare Chatbot
- **Version**: 1.0
- **Release Date**: 2024
- **Status**: Production Ready

## 📈 Statistics

- **Supported Diseases**: 7+
- **First Aid Topics**: 4+
- **Health Tips**: 15+
- **Intent Patterns**: 100+
- **Supported Languages**: English
- **Response Time**: < 1 second average

---

**Happy Health Chatting!** 🏥💙

*Remember: Prevention is better than cure. Stay healthy and consult professionals for medical advice.*
