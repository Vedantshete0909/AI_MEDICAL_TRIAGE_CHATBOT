
from flask import Flask, render_template, request

from chatbot.symptom_extractor import extract_symptoms
from chatbot.disease_predictor import predict_disease
from chatbot.department_mapper import recommend_department
from chatbot.triage_classifier import classify_triage
from chatbot.database_manager import save_patient
from chatbot.report_generator import generate_report
from chatbot.voice_input import get_voice_input

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":
        if request.form.get("voice"):
            user_text = get_voice_input()
        else:
            user_text = request.form["symptoms"]

        # Extract Symptoms
        symptoms = extract_symptoms(user_text)

        # Predict Disease
        disease = predict_disease(symptoms)

        # Recommend Department
        department = recommend_department(symptoms)

        # Classify Triage
        triage = classify_triage(symptoms)

        # Save to Database
        save_patient(
            symptoms,
            disease,
            department,
            triage
        )

        # Generate PDF Report
        generate_report(
            symptoms,
            disease,
            department,
            triage
        )

        # Show Result
        result = f"""
Symptoms Found:
{', '.join(symptoms)}

Predicted Disease:
{disease}

Recommended Department:
{department}

Triage Level:
{triage}
"""

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)