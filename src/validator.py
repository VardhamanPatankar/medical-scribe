import json

from models import ClinicalData


def validate_clinical_data(data: ClinicalData):
    issues = []

    # Chief complaint
    if not data.chief_complaint:
        issues.append("Missing chief complaint.")

    # Symptoms
    if not data.symptoms:
        issues.append("No symptoms documented.")

    # Medications
    seen = set()

    for med in data.medications:

        name = med.name.strip().lower()

        if name in seen:
            issues.append(f"Duplicate medication: {med.name}")
        else:
            seen.add(name)

        if not med.dosage:
            issues.append(f"{med.name}: Missing dosage.")

        if not med.frequency:
            issues.append(f"{med.name}: Missing frequency.")

    # Diagnosis without symptoms
    if data.diagnosis.value and not data.symptoms:
        issues.append(
            "Diagnosis present without supporting symptoms."
        )

    # Follow-up
    if not data.follow_up:
        issues.append("Missing follow-up instructions.")

    return issues


def save_validation_report(issues, output_file):

    with open(output_file, "w", encoding="utf-8") as f:

        f.write("VALIDATION REPORT\n")
        f.write("=" * 50 + "\n\n")

        if not issues:
            f.write("No validation issues found.\n")
            return

        for i, issue in enumerate(issues, start=1):
            f.write(f"{i}. {issue}\n")


if __name__ == "__main__":

    with open("output/clinical_data.json", encoding="utf-8") as f:
        data = ClinicalData.model_validate(json.load(f))

    issues = validate_clinical_data(data)

    save_validation_report(
        issues,
        "output/validation_report.txt"
    )

    print("Validation completed.")