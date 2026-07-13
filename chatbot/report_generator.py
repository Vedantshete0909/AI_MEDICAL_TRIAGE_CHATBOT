from reportlab.platypus import SimpleDocTemplate 
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(symptoms, disease, department, triage):

    pdf_file = "reports/medical_report.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Medical Triage Report", styles['Title']))
    content.append(Spacer(1, 12))

    content.append(
        Paragraph(f"Symptoms: {', '.join(symptoms)}", styles['Normal'])
    )

    content.append(
        Paragraph(f"Disease: {disease}", styles['Normal'])
    )

    content.append(
        Paragraph(f"Department: {department}", styles['Normal'])
    )

    content.append(
        Paragraph(f"Triage Level: {triage}", styles['Normal'])
    )

    doc.build(content)

    return pdf_file
