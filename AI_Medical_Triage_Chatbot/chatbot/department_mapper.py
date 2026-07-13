def recommend_department(symptoms):

    if "chest pain" in symptoms:
        return "Cardiology"

    elif "skin rash" in symptoms:
        return "Dermatology"

    elif "joint pain" in symptoms:
        return "Orthopedics"

    elif "eye pain" in symptoms:
        return "Ophthalmology"

    elif "stomach pain" in symptoms:
        return "Gastroenterology"

    elif "vomiting" in symptoms:
        return "Gastroenterology"

    elif "diarrhea" in symptoms:
        return "Gastroenterology"

    else:
        return "General Medicine"