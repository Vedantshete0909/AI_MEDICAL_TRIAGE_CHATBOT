def recommend_department(symptoms):

    symptoms = [s.lower() for s in symptoms]

    # Emergency Medicine
    if "chest pain" in symptoms and "breathing difficulty" in symptoms:
        return "Emergency Medicine"

    # Cardiology
    elif "chest pain" in symptoms:
        return "Cardiology"

    # Pulmonology
    elif "breathing difficulty" in symptoms or "cough" in symptoms:
        return "Pulmonology"

    # Gastroenterology
    elif ("stomach pain" in symptoms or
          "vomiting" in symptoms or
          "diarrhea" in symptoms):
        return "Gastroenterology"

    # Dermatology
    elif "skin rash" in symptoms:
        return "Dermatology"

    # Orthopedics
    elif "joint pain" in symptoms:
        return "Orthopedics"

    # Neurology
    elif "headache" in symptoms:
        return "Neurology"

    # Infectious Diseases
    elif "fever" in symptoms and "skin rash" in symptoms:
        return "Infectious Diseases"

    # ENT (Ear, Nose and Throat)
    elif ("ear pain" in symptoms or
          "sore throat" in symptoms or
          "sinus pain" in symptoms or
          "nasal congestion" in symptoms):
        return "ENT"

    # Nephrology (Kidney)
    elif ("burning urination" in symptoms or
          "frequent urination" in symptoms or
          "blood in urine" in symptoms or
          "swelling of feet" in symptoms or
          "lower back pain" in symptoms):
        return "Nephrology"

    # Ophthalmology (Eye)
    elif ("eye pain" in symptoms or
          "blurred vision" in symptoms):
        return "Ophthalmology"

    # Endocrinology
    elif ("excessive thirst" in symptoms or
          "weight loss" in symptoms):
        return "Endocrinology"

    # Rheumatology
    elif ("joint pain" in symptoms and
          "skin rash" in symptoms):
        return "Rheumatology"

    # Internal Medicine
    elif "fever" in symptoms:
        return "Internal Medicine"

    # General Medicine
    else:
        return "General Medicine"