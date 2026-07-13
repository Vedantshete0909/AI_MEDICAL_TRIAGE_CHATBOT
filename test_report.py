from chatbot.report_generator import generate_report

generate_report(
    ["fever", "cough"],
    "Flu",
    "General Medicine",
    "Routine"
)

print("PDF Generated Successfully")