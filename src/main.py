from extractor import extract_clinical_information, save_clinical_data
from validator import validate_clinical_data, save_validation_report
from summary import generate_summary


def main():
    print("Reading transcript...")

    with open("input/conversation.txt", encoding="utf-8") as f:
        transcript = f.read()

    print("Extracting clinical information...")
    clinical_data = extract_clinical_information(transcript)

    print("Saving structured JSON...")
    save_clinical_data(
        clinical_data,
        "output/clinical_data.json"
    )

    print("Validating extracted data...")
    issues = validate_clinical_data(clinical_data)

    save_validation_report(
        issues,
        "output/validation_report.txt"
    )

    print("Generating consultation summary...")
    generate_summary(clinical_data)

    print("\nProject completed successfully!")
    print("Generated files:")
    print(" - output/clinical_data.json")
    print(" - output/validation_report.txt")
    print(" - output/consultation_summary.docx")


if __name__ == "__main__":
    main()