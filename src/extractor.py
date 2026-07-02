import json

from llm import ask_llm
from models import ClinicalData
from prompts import EXTRACTION_PROMPT


def normalize_output(data: dict) -> dict:
    """
    Normalize slight variations in LLM JSON output.
    """

    # Past Medical History
    if "past_medical_history" in data:
        normalized = []
        for item in data["past_medical_history"]:
            if isinstance(item, dict):
                normalized.append(
                    item.get("condition")
                    or item.get("finding")
                    or ""
                )
            else:
                normalized.append(item)
        data["past_medical_history"] = normalized

    # Allergies
    if "allergies" in data:
        normalized = []
        for item in data["allergies"]:
            if isinstance(item, dict):
                normalized.append(item.get("name", ""))
            else:
                normalized.append(item)
        data["allergies"] = normalized

    # Lifestyle Advice
    if "lifestyle_advice" in data:
        normalized = []
        for item in data["lifestyle_advice"]:
            if isinstance(item, dict):
                normalized.append(item.get("advice", ""))
            else:
                normalized.append(item)
        data["lifestyle_advice"] = normalized

    # Investigations
    if "investigations" in data:
        for item in data["investigations"]:
            if isinstance(item, dict) and "source" not in item:
                item["source"] = "explicit"

    return data


def extract_clinical_information(transcript: str) -> ClinicalData:

    prompt = f"{EXTRACTION_PROMPT}\n\nConversation:\n{transcript}"

    response = ask_llm(prompt, json_output=True)

    try:
        data = json.loads(response)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON returned by LLM:\n\n{response}"
        ) from e

    data = normalize_output(data)

    return ClinicalData.model_validate(data)


def save_clinical_data(data: ClinicalData, output_path: str):

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            data.model_dump(),
            f,
            indent=4,
            ensure_ascii=False,
        )


if __name__ == "__main__":

    with open("input/conversation.txt", encoding="utf-8") as f:
        transcript = f.read()

    clinical_data = extract_clinical_information(transcript)

    save_clinical_data(
        clinical_data,
        "output/clinical_data.json"
    )

    print("Clinical data extracted successfully.")