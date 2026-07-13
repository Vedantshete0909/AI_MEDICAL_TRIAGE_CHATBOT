SYMPTOMS = [
    "fever",
    "cough",
    "headache",
    "chest pain",
    "breathing difficulty",
    "stomach pain",
    "skin rash",
    "joint pain",
    "eye pain",
    "cold",
    "vomiting",
    "diarrhea"
]

def extract_symptoms(text):

    found = []

    text = text.lower()

    for symptom in SYMPTOMS:
        if symptom in text:
            found.append(symptom)

    return found