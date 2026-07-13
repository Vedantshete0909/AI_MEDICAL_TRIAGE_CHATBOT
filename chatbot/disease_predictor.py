import pickle
import numpy as np

with open("models/disease_model.pkl", "rb") as f:
    model = pickle.load(f)

def predict_disease(symptoms):

    features = [
        int("fever" in symptoms),
        int("cough" in symptoms),
        int("headache" in symptoms),
        int("chest pain" in symptoms)
    ]

    probs = model.predict_proba([features])[0]

    classes = model.classes_

    results = sorted(
        zip(classes, probs),
        key=lambda x: x[1],
        reverse=True
    )

    return results[:3]