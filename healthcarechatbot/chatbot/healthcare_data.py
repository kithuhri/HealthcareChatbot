"""
Healthcare Data Module
Contains comprehensive healthcare information including diseases, symptoms, treatments, etc.
"""

# Disease Information Database
DISEASES_DATABASE = {
    "diabetes": {
        "name": "Diabetes",
        "description": "Diabetes is a metabolic disorder characterized by high blood sugar levels over a prolonged period.",
        "symptoms": [
            "Increased thirst",
            "Frequent urination",
            "Fatigue",
            "Blurred vision",
            "Numbness or tingling in hands or feet",
            "Unexplained weight loss",
            "Slow healing of wounds"
        ],
        "causes": [
            "Genetic factors",
            "Sedentary lifestyle",
            "Obesity",
            "Poor diet",
            "Age and hormonal changes",
            "Pancreatic dysfunction"
        ],
        "precautions": [
            "Maintain healthy weight",
            "Regular physical activity",
            "Balanced diet low in sugar",
            "Regular blood sugar monitoring",
            "Stress management",
            "Adequate sleep",
            "Regular health checkups"
        ],
        "treatments": [
            "Medication (Metformin, Insulin)",
            "Dietary changes",
            "Regular exercise",
            "Blood sugar monitoring",
            "Weight management"
        ]
    },
    "hypertension": {
        "name": "Hypertension (High Blood Pressure)",
        "description": "Hypertension is a chronic condition where blood pressure is persistently elevated.",
        "symptoms": [
            "Headaches",
            "Shortness of breath",
            "Nosebleeds",
            "Fatigue",
            "Dizziness",
            "Chest pain",
            "Vision changes"
        ],
        "causes": [
            "Obesity",
            "Sedentary lifestyle",
            "High sodium diet",
            "Stress",
            "Genetic factors",
            "Excessive alcohol",
            "Age and hormonal factors"
        ],
        "precautions": [
            "Reduce sodium intake",
            "Regular exercise",
            "Weight management",
            "Stress reduction",
            "Limit alcohol",
            "Increase potassium intake",
            "Regular monitoring"
        ],
        "treatments": [
            "Antihypertensive medications",
            "Lifestyle modifications",
            "DASH diet",
            "Regular exercise",
            "Stress management"
        ]
    },
    "asthma": {
        "name": "Asthma",
        "description": "Asthma is a chronic inflammatory disorder of the airways.",
        "symptoms": [
            "Shortness of breath",
            "Chest tightness",
            "Wheezing",
            "Coughing (especially at night)",
            "Difficulty during physical activity"
        ],
        "causes": [
            "Genetic factors",
            "Allergies",
            "Environmental factors",
            "Air pollution",
            "Respiratory infections",
            "Exercise",
            "Stress"
        ],
        "precautions": [
            "Avoid triggers",
            "Regular exercise",
            "Clean environment",
            "Air purifier use",
            "Avoid allergens",
            "Maintain healthy weight",
            "Stress management"
        ],
        "treatments": [
            "Bronchodilators",
            "Corticosteroids",
            "Leukotriene modifiers",
            "Immunotherapy",
            "Trigger avoidance"
        ]
    },
    "flu": {
        "name": "Influenza (Flu)",
        "description": "Flu is a contagious respiratory illness caused by influenza viruses.",
        "symptoms": [
            "Fever",
            "Cough",
            "Sore throat",
            "Body aches",
            "Headache",
            "Fatigue",
            "Nasal congestion"
        ],
        "causes": [
            "Influenza virus",
            "Airborne transmission",
            "Close contact with infected persons",
            "Contaminated surfaces"
        ],
        "precautions": [
            "Annual flu vaccination",
            "Hand hygiene",
            "Cover nose when coughing",
            "Avoid close contact with sick persons",
            "Maintain healthy immune system",
            "Stay home when sick",
            "Proper nutrition and sleep"
        ],
        "treatments": [
            "Antiviral medications",
            "Rest and hydration",
            "Over-the-counter pain relievers",
            "Throat lozenges",
            "Humidifier use",
            "Supportive care"
        ]
    },
    "covid-19": {
        "name": "COVID-19",
        "description": "COVID-19 is a disease caused by the SARS-CoV-2 virus.",
        "symptoms": [
            "Fever",
            "Dry cough",
            "Fatigue",
            "Loss of taste or smell",
            "Difficulty breathing",
            "Headache",
            "Muscle or body aches",
            "Sore throat"
        ],
        "causes": [
            "SARS-CoV-2 virus",
            "Airborne transmission",
            "Close contact with infected persons",
            "Contaminated surfaces"
        ],
        "precautions": [
            "Vaccination",
            "Hand hygiene",
            "Wear masks in crowded areas",
            "Social distancing",
            "Ventilation",
            "Regular testing if exposed",
            "Quarantine if positive"
        ],
        "treatments": [
            "Antiviral medications",
            "Rest and hydration",
            "Oxygen therapy if needed",
            "Hospitalization for severe cases",
            "Supportive care"
        ]
    },
    "migraine": {
        "name": "Migraine",
        "description": "Migraine is a neurological condition causing intense throbbing headaches.",
        "symptoms": [
            "Severe headache",
            "Nausea",
            "Vomiting",
            "Sensitivity to light",
            "Sensitivity to sound",
            "Aura (visual disturbances)",
            "Fatigue"
        ],
        "causes": [
            "Genetics",
            "Hormonal changes",
            "Stress",
            "Food triggers",
            "Sleep disruption",
            "Environmental changes",
            "Caffeine withdrawal"
        ],
        "precautions": [
            "Identify and avoid triggers",
            "Manage stress",
            "Regular sleep schedule",
            "Balanced meals",
            "Stay hydrated",
            "Regular exercise",
            "Limit caffeine"
        ],
        "treatments": [
            "Triptans",
            "Pain relievers",
            "Beta-blockers",
            "Antidepressants",
            "Lifestyle changes",
            "Relaxation techniques",
            "Preventive medications"
        ]
    },
    "anxiety": {
        "name": "Anxiety Disorder",
        "description": "Anxiety disorder involves persistent worry and fear affecting daily life.",
        "symptoms": [
            "Excessive worry",
            "Restlessness",
            "Irritability",
            "Muscle tension",
            "Sleep disturbances",
            "Difficulty concentrating",
            "Panic attacks"
        ],
        "causes": [
            "Genetic factors",
            "Life stress",
            "Trauma",
            "Medical conditions",
            "Caffeine overuse",
            "Sleep deprivation",
            "Hormonal changes"
        ],
        "precautions": [
            "Stress management",
            "Regular exercise",
            "Meditation and yoga",
            "Adequate sleep",
            "Limit caffeine",
            "Social connections",
            "Professional help when needed"
        ],
        "treatments": [
            "Psychotherapy",
            "Cognitive behavioral therapy",
            "Anti-anxiety medications",
            "Relaxation techniques",
            "Lifestyle modifications",
            "Support groups"
        ]
    }
}

# First Aid Information
FIRST_AID_GUIDE = {
    "burn": {
        "title": "Minor Burn First Aid",
        "steps": [
            "1. Cool the burn: Run cool (not cold) water over the burn for 10-20 minutes",
            "2. Remove jewelry or tight clothing before swelling",
            "3. Do NOT use ice directly on the skin",
            "4. Apply antibiotic ointment",
            "5. Cover with sterile gauze or bandage",
            "6. Take over-the-counter pain relief if needed",
            "7. Monitor for infection signs",
            "WARNING: For severe burns, seek immediate medical attention"
        ]
    },
    "wound": {
        "title": "Wound Care",
        "steps": [
            "1. Wash hands with soap and water",
            "2. Apply pressure with clean cloth to stop bleeding",
            "3. Rinse wound gently with clean water",
            "4. Apply antibiotic ointment",
            "5. Cover with sterile bandage",
            "6. Change bandage daily",
            "7. Watch for signs of infection",
            "WARNING: For deep wounds, seek medical attention"
        ]
    },
    "choking": {
        "title": "Choking Emergency",
        "steps": [
            "1. Encourage coughing if person can cough",
            "2. Perform Heimlich maneuver if person cannot cough",
            "3. Position person standing and face forward",
            "4. Stand behind the person",
            "5. Place fist above navel, below ribcage",
            "6. Thrust inward and upward",
            "7. Repeat until object is dislodged",
            "WARNING: Call emergency services (911) if unsuccessful"
        ]
    },
    "fracture": {
        "title": "Fracture/Sprain Care",
        "steps": [
            "1. Stop all movement of affected area",
            "2. Apply ice wrapped in cloth for 20 minutes",
            "3. Remove any tight jewelry",
            "4. Elevate the injured limb",
            "5. Use compression bandage (not too tight)",
            "6. Keep limb immobilized",
            "7. Take pain relief medication",
            "WARNING: Seek medical evaluation for proper diagnosis"
        ]
    }
}

# Health Tips Database
HEALTH_TIPS = [
    "Drink at least 8 glasses of water daily to stay hydrated",
    "Exercise for at least 30 minutes daily for better health",
    "Get 7-8 hours of sleep each night for proper recovery",
    "Eat a balanced diet rich in fruits, vegetables, and proteins",
    "Practice stress management through meditation or yoga",
    "Regular health checkups can detect problems early",
    "Limit processed foods and excessive sugar intake",
    "Maintain a healthy body weight for optimal health",
    "Avoid smoking and excessive alcohol consumption",
    "Stay socially connected for mental health benefits",
    "Take breaks from screens to reduce eye strain",
    "Wash hands frequently to prevent infections",
    "Keep your living space clean and well-ventilated",
    "Practice good hygiene habits daily",
    "Include fiber in your diet for digestive health"
]

# Emergency Contacts
EMERGENCY_CONTACTS = {
    "emergency": "911",
    "poison_control": "1-800-222-1222",
    "mental_health_crisis": "988",
    "domestic_violence": "1-800-799-7233",
    "suicide_prevention": "988"
}

# Function to get disease information
def get_disease_info(disease_name):
    """Retrieve disease information"""
    disease_key = disease_name.lower().strip()
    return DISEASES_DATABASE.get(disease_key, None)

# Function to get first aid guidance
def get_first_aid(injury_type):
    """Retrieve first aid guidance"""
    injury_key = injury_type.lower().strip()
    return FIRST_AID_GUIDE.get(injury_key, None)

# Function to calculate BMI
def calculate_bmi(weight_kg, height_cm):
    """Calculate Body Mass Index"""
    if height_cm <= 0 or weight_kg <= 0:
        return None, "Invalid measurements"
    
    height_m = height_cm / 100
    bmi = weight_kg / (height_m * height_m)
    
    if bmi < 18.5:
        category = "Underweight"
        advice = "Consult a doctor for proper nutrition guidance"
    elif 18.5 <= bmi < 25:
        category = "Normal weight"
        advice = "Maintain current lifestyle and healthy habits"
    elif 25 <= bmi < 30:
        category = "Overweight"
        advice = "Consider increasing exercise and balanced diet"
    else:
        category = "Obese"
        advice = "Consult a doctor for weight management plan"
    
    return round(bmi, 2), category, advice

# Symptom to disease mapping (for symptom checking)
SYMPTOM_TO_DISEASE = {
    "fever": ["flu", "covid-19"],
    "cough": ["asthma", "flu", "covid-19"],
    "headache": ["migraine", "flu"],
    "shortness of breath": ["asthma", "hypertension"],
    "chest pain": ["hypertension", "anxiety"],
    "fatigue": ["diabetes", "flu", "covid-19", "anxiety"],
    "body aches": ["flu", "covid-19"],
    "anxiety": ["anxiety"],
    "worry": ["anxiety"],
    "trembling": ["anxiety"]
}
