import sqlite3

# Connect to database
conn = sqlite3.connect("database/medical.db", check_same_thread=False)
cursor = conn.cursor()

def save_patient(symptoms, disease, department, triage):
    try:
        # Convert lists into strings
        if isinstance(symptoms, list):
            symptoms = ", ".join(symptoms)

        if isinstance(disease, list):
            disease = disease[0] if len(disease) > 0 else "Unknown"

        if isinstance(department, list):
            department = department[0] if len(department) > 0 else "General Medicine"

        if isinstance(triage, list):
            triage = triage[0] if len(triage) > 0 else "Routine"

        cursor.execute("""
            INSERT INTO patient_history
            (symptoms, disease, department, triage)
            VALUES (?, ?, ?, ?)
        """, (symptoms, disease, department, triage))

        conn.commit()

        print("Patient data saved successfully!")

    except Exception as e:
        print("Database Error:", e)


def get_all_patients():
    cursor.execute("""
        SELECT * FROM patient_history
        ORDER BY timestamp DESC
    """)
    return cursor.fetchall()