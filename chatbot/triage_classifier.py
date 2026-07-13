def classify_triage(symptoms):

    emergency = [
        "chest pain",
        "breathing difficulty"
    ]

    urgent = [
        "fever",
        "vomiting"
    ]

    for symptom in symptoms:
        if symptom in emergency:
            return "Emergency"

    for symptom in symptoms:
        if symptom in urgent:
            return "Urgent"

    return "Routine"