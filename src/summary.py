from docx import Document
from models import ClinicalData
import json


def generate_summary(data: ClinicalData):
    doc = Document()

    doc.add_heading("Consultation Summary", level=1)

    doc.add_heading("Chief Complaint", level=2)
    doc.add_paragraph(data.chief_complaint)

    doc.add_heading("Symptoms", level=2)
    for symptom in data.symptoms:
        doc.add_paragraph(
            f"{symptom.name} ({symptom.duration})",
            style="List Bullet"
        )

    doc.add_heading("Past Medical History", level=2)
    for history in data.past_medical_history:
        doc.add_paragraph(history, style="List Bullet")

    doc.add_heading("Diagnosis", level=2)
    doc.add_paragraph(
        f"{data.diagnosis.value} ({data.diagnosis.source})"
    )

    doc.add_heading("Medications", level=2)

    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"

    header = table.rows[0].cells
    header[0].text = "Medicine"
    header[1].text = "Dosage"
    header[2].text = "Frequency"
    header[3].text = "Duration"

    for med in data.medications:
        row = table.add_row().cells
        row[0].text = med.name
        row[1].text = med.dosage
        row[2].text = med.frequency
        row[3].text = med.duration

    doc.add_heading("Investigations", level=2)
    for inv in data.investigations:
        doc.add_paragraph(inv.name, style="List Bullet")

    doc.add_heading("Lifestyle Advice", level=2)
    for advice in data.lifestyle_advice:
        doc.add_paragraph(advice, style="List Bullet")

    doc.add_heading("Follow Up", level=2)
    doc.add_paragraph(data.follow_up if data.follow_up else "Not mentioned")

    doc.save("output/consultation_summary.docx")


if __name__ == "__main__":
    with open("output/clinical_data.json", encoding="utf-8") as f:
        data = ClinicalData.model_validate(json.load(f))

    generate_summary(data)

    print("Consultation summary generated successfully.")