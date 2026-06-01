"""
NLP Module
Natural Language Processing for Healthcare Chatbot
Implements tokenization, lemmatization, TF-IDF, and cosine similarity
"""

import json
import re
import string
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from chatbot.healthcare_data import (
    DISEASES_DATABASE, FIRST_AID_GUIDE, HEALTH_TIPS,
    SYMPTOM_TO_DISEASE, calculate_bmi, get_disease_info, get_first_aid
)

# Try to import NLTK, if not available use basic text processing
try:
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize
    from nltk.stem import WordNetLemmatizer
    
    # Download required NLTK data
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt')
    
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords')
    
    try:
        nltk.data.find('corpora/wordnet')
    except LookupError:
        nltk.download('wordnet')
    
    NLTK_AVAILABLE = True
except:
    NLTK_AVAILABLE = False

class HealthcareChatbotNLP:
    """Healthcare Chatbot NLP Engine"""
    
    def __init__(self):
        """Initialize the NLP engine"""
        self.intents = self._load_intents()
        self.vectorizer = TfidfVectorizer(lowercase=True, stop_words='english')
        self.disease_names = list(DISEASES_DATABASE.keys())
        self.setup_vectorizers()
        
        if NLTK_AVAILABLE:
            self.lemmatizer = WordNetLemmatizer()
            self.stop_words = set(stopwords.words('english'))
        else:
            self.lemmatizer = None
            self.stop_words = self._get_basic_stopwords()
    
    def _get_basic_stopwords(self):
        """Get basic English stopwords without NLTK"""
        return {
            'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from',
            'has', 'have', 'he', 'in', 'is', 'it', 'its', 'of', 'on', 'or',
            'that', 'the', 'this', 'to', 'was', 'will', 'with', 'you'
        }
    
    def _load_intents(self):
        """Load intents from JSON file"""
        try:
            with open('chatbot/intents.json', 'r') as f:
                data = json.load(f)
                return data.get('intents', [])
        except Exception as e:
            print(f"Error loading intents: {e}")
            return []
    
    def setup_vectorizers(self):
        """Setup TF-IDF vectorizers for different purposes"""
        # For intent matching
        all_patterns = []
        for intent in self.intents:
            all_patterns.extend(intent.get('patterns', []))
        
        if all_patterns:
            self.intent_matrix = self.vectorizer.fit_transform(all_patterns)
            self.patterns = all_patterns
    
    def tokenize(self, text):
        """Tokenize text into words"""
        if NLTK_AVAILABLE:
            tokens = word_tokenize(text.lower())
        else:
            # Basic tokenization without NLTK
            text = text.lower()
            text = re.sub(r'[^\w\s]', ' ', text)
            tokens = text.split()
        
        return tokens
    
    def remove_stopwords(self, tokens):
        """Remove stopwords from tokens"""
        return [token for token in tokens if token not in self.stop_words]
    
    def lemmatize(self, tokens):
        """Lemmatize tokens"""
        if NLTK_AVAILABLE and self.lemmatizer:
            return [self.lemmatizer.lemmatize(token) for token in tokens]
        else:
            # Basic lemmatization without NLTK
            lemma_rules = {
                'ies': 'y',
                'es': '',
                's': ''
            }
            lemmatized = []
            for token in tokens:
                for suffix, replacement in lemma_rules.items():
                    if token.endswith(suffix):
                        lemmatized.append(token[:-len(suffix)] + replacement)
                        break
                else:
                    lemmatized.append(token)
            return lemmatized
    
    def preprocess_text(self, text):
        """Complete text preprocessing"""
        tokens = self.tokenize(text)
        tokens = self.remove_stopwords(tokens)
        tokens = self.lemmatize(tokens)
        return ' '.join(tokens)
    
    def find_intent(self, user_input):
        """Find the best matching intent using TF-IDF and cosine similarity"""
        processed_input = self.preprocess_text(user_input)
        
        if not processed_input:
            processed_input = user_input.lower()
        
        # Vectorize user input
        user_vector = self.vectorizer.transform([processed_input])
        
        # Calculate similarity with all patterns
        similarities = cosine_similarity(user_vector, self.intent_matrix)[0]
        
        # Find best match
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]
        
        # Find which intent this pattern belongs to
        pattern_count = 0
        for intent in self.intents:
            intent_patterns = intent.get('patterns', [])
            pattern_count += len(intent_patterns)
            
            if best_idx < pattern_count:
                if best_score > 0.3:  # Confidence threshold
                    return intent
                else:
                    return None
        
        return None
    
    def check_disease_query(self, user_input):
        """Check if user is asking about a disease"""
        processed = self.preprocess_text(user_input)
        
        for disease in self.disease_names:
            if disease in processed or disease in user_input.lower():
                return disease
        
        return None
    
    def check_symptoms(self, user_input):
        """Extract symptoms from user input"""
        processed = user_input.lower()
        found_symptoms = []
        found_diseases = []
        
        for symptom, diseases in SYMPTOM_TO_DISEASE.items():
            if symptom in processed:
                found_symptoms.append(symptom)
                found_diseases.extend(diseases)
        
        # Remove duplicates
        found_diseases = list(set(found_diseases))
        
        return found_symptoms, found_diseases
    
    def check_bmi_request(self, user_input):
        """Check if user wants to calculate BMI"""
        processed = user_input.lower()
        bmi_keywords = ['bmi', 'body mass', 'weight', 'calculate', 'check']
        return any(keyword in processed for keyword in bmi_keywords)
    
    def check_first_aid_request(self, user_input):
        """Check if user is asking for first aid"""
        processed = user_input.lower()
        first_aid_keywords = ['first aid', 'emergency', 'accident', 'burn', 'wound', 'choking', 'fracture', 'help']
        
        for keyword in first_aid_keywords:
            if keyword in processed:
                return keyword
        
        return None
    
    def extract_bmi_values(self, text):
        """Extract weight and height values from user input"""
        # Try to find numbers in the text
        numbers = re.findall(r'\d+\.?\d*', text)
        
        if len(numbers) >= 2:
            try:
                weight = float(numbers[0])
                height = float(numbers[1])
                return weight, height
            except:
                pass
        
        return None, None
    
    def generate_response(self, intent):
        """Generate response from intent"""
        if not intent:
            return "I'm sorry, I couldn't understand your query. Could you please rephrase?"
        
        responses = intent.get('responses', [])
        
        if responses:
            import random
            return random.choice(responses)
        else:
            return "I'm unable to provide information on this topic. Please consult a healthcare professional."
    
    def handle_disease_query(self, disease_name):
        """Generate disease information response"""
        disease_info = get_disease_info(disease_name)
        
        if not disease_info:
            return f"I don't have detailed information about {disease_name}. Please consult a healthcare professional."
        
        response = f"<b>{disease_info['name']}</b>\n\n"
        response += f"<b>Description:</b> {disease_info['description']}\n\n"
        
        response += "<b>Symptoms:</b>\n"
        for symptom in disease_info['symptoms'][:5]:
            response += f"• {symptom}\n"
        
        response += "\n<b>Causes:</b>\n"
        for cause in disease_info['causes'][:4]:
            response += f"• {cause}\n"
        
        response += "\n<b>Precautions:</b>\n"
        for precaution in disease_info['precautions'][:4]:
            response += f"• {precaution}\n"
        
        response += "\n<b>Treatments:</b>\n"
        for treatment in disease_info['treatments'][:4]:
            response += f"• {treatment}\n"
        
        response += "\n<i>⚠️ Please consult a healthcare professional for proper diagnosis and treatment.</i>"
        
        return response
    
    def handle_symptom_check(self, symptoms, diseases):
        """Generate symptom checking response"""
        if not symptoms:
            return "Please describe your symptoms so I can help identify possible conditions."
        
        response = "Based on the symptoms you mentioned:\n\n"
        response += "<b>Your Symptoms:</b>\n"
        for symptom in symptoms:
            response += f"• {symptom.capitalize()}\n"
        
        if diseases:
            response += "\n<b>Possible Conditions:</b>\n"
            for disease in diseases[:3]:
                response += f"• {disease.capitalize()}\n"
        
        response += "\n<b>⚠️ Important:</b> This is not a diagnosis. Please consult a healthcare professional for proper evaluation.\n"
        response += "For emergency symptoms, call emergency services immediately."
        
        return response
    
    def handle_bmi_response(self, weight, height):
        """Generate BMI calculation response"""
        bmi, category, advice = calculate_bmi(weight, height)
        
        if bmi is None:
            return "Please provide valid weight (in kg) and height (in cm) values."
        
        response = f"<b>BMI Calculation Results:</b>\n\n"
        response += f"Weight: {weight} kg\n"
        response += f"Height: {height} cm\n\n"
        response += f"<b>Your BMI: {bmi}</b>\n"
        response += f"<b>Category: {category}</b>\n\n"
        response += f"<b>Recommendation:</b> {advice}"
        
        return response
    
    def handle_first_aid(self, injury_type):
        """Generate first aid guidance"""
        first_aid = get_first_aid(injury_type)
        
        if not first_aid:
            return f"I don't have specific first aid information for {injury_type}. Please call emergency services for serious injuries."
        
        response = f"<b>{first_aid['title']}</b>\n\n"
        response += "<b>Steps to Follow:</b>\n"
        for step in first_aid['steps']:
            response += f"{step}\n"
        
        return response

# Global NLP instance
nlp_engine = None

def get_nlp_engine():
    """Get or create NLP engine instance"""
    global nlp_engine
    if nlp_engine is None:
        nlp_engine = HealthcareChatbotNLP()
    return nlp_engine

def process_user_query(user_input):
    """Process user query and generate response"""
    nlp = get_nlp_engine()
    
    # Check for disease queries
    disease = nlp.check_disease_query(user_input)
    if disease:
        return nlp.handle_disease_query(disease)
    
    # Check for symptom queries
    symptoms, diseases = nlp.check_symptoms(user_input)
    if symptoms:
        return nlp.handle_symptom_check(symptoms, diseases)
    
    # Check for BMI request
    if nlp.check_bmi_request(user_input):
        weight, height = nlp.extract_bmi_values(user_input)
        if weight and height:
            return nlp.handle_bmi_response(weight, height)
        else:
            return "To calculate BMI, please provide your weight (in kg) and height (in cm). Example: '70 kg and 175 cm'"
    
    # Check for first aid request
    injury_type = nlp.check_first_aid_request(user_input)
    if injury_type:
        return nlp.handle_first_aid(injury_type)
    
    # Find intent
    intent = nlp.find_intent(user_input)
    if intent:
        return nlp.generate_response(intent)
    
    # Default response
    return "I'm not sure how to help with that. Could you ask about diseases, symptoms, health tips, or first aid? Or type 'help' for more information."
