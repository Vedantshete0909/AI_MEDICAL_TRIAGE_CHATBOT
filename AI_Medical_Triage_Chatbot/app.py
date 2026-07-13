from flask import Flask, render_template, request

from chatbot.symptom_extractor import extract_symptoms
from chatbot.department_mapper import recommend_department

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        user_text = request.form["symptoms"]

        symptoms = extract_symptoms(user_text)

        department = recommend_department(symptoms)

        if symptoms:
            result = f"""
Symptoms Found: {', '.join(symptoms)}

Recommended Department:
{department}
"""
        else:
            result = "No symptoms detected. Please describe your symptoms more clearly."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)