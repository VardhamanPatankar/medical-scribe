# AI Medical Scribe – Doctor–Patient Conversation to Prescription

## Project Overview

This project implements an **AI-powered Medical Scribe** that converts an unstructured doctor–patient conversation into structured clinical information and a human-readable consultation summary.

The application uses a **local Large Language Model (Llama 3.2 via Ollama)** to extract important medical entities from a transcript and then validates, structures, and formats the information into multiple outputs.

---

## Features

- Extracts key clinical information from a doctor–patient conversation
- Generates structured clinical data in JSON format
- Creates a professional consultation summary in DOCX format
- Performs validation to detect missing or inconsistent information
- Flags missing clinical details instead of fabricating information
- Modular and reusable Python code

---

## Clinical Information Extracted

The system extracts:

- Chief Complaint
- Symptoms and Duration
- Past Medical History
- Medications
- Allergies
- Investigations Recommended
- Diagnosis
- Lifestyle Advice
- Follow-up Instructions

Each extracted entity is marked as **Explicit** or **Inferred** wherever applicable.

---

## Project Architecture

```
Doctor–Patient Transcript
            │
            ▼
     Llama 3.2 (Ollama)
            │
            ▼
   Structured JSON Extraction
            │
            ▼
   Data Normalization & Validation
            │
      ┌─────┴─────┐
      ▼           ▼
Clinical JSON   Validation Report
      │
      ▼
Consultation Summary (.docx)
```

---

## Project Structure

```
medical-scribe/
│
├── input/
│   └── conversation.txt
│
├── output/
│   ├── clinical_data.json
│   ├── consultation_summary.docx
│   └── validation_report.txt
│
├── src/
│   ├── extractor.py
│   ├── llm.py
│   ├── main.py
│   ├── models.py
│   ├── prompts.py
│   ├── summary.py
│   └── validator.py
│
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python 3
- Ollama
- Llama 3.2
- Pydantic
- python-docx

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd medical-scribe
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama from:

https://ollama.com/download

### 5. Pull the Llama 3.2 model

```bash
ollama pull llama3.2
```

---

## Running the Project

Place the doctor–patient conversation inside:

```
input/conversation.txt
```

Run:

```bash
python src/main.py
```

---

## Output Files

The project generates:

### 1. Structured Clinical Data

```
output/clinical_data.json
```

Contains structured medical information extracted from the transcript.

### 2. Validation Report

```
output/validation_report.txt
```

Lists missing or inconsistent information detected during validation.

### 3. Consultation Summary

```
output/consultation_summary.docx
```

A human-readable consultation summary containing diagnosis, medications, investigations, lifestyle advice, and follow-up instructions.

---

## Validation Rules

The validator checks for:

- Missing chief complaint
- Missing symptoms
- Missing medication dosage
- Missing medication frequency
- Duplicate medications
- Diagnosis without supporting symptoms
- Missing follow-up instructions

Instead of generating missing clinical information, the application reports these issues in the validation report.

---

## Assumptions

- The transcript is in English.
- The doctor–patient conversation is reasonably well structured.
- Llama 3.2 is available locally through Ollama.
- The extracted information depends on the quality of the transcript.

---

## Limitations

- Extraction accuracy depends on the language model.
- Small local LLMs may occasionally omit certain fields.
- The project currently processes text transcripts only.
- Medical recommendations should always be reviewed by a qualified healthcare professional.

---

## Future Improvements

- Support direct speech-to-text transcription from audio.
- Use domain-specific medical language models.
- Integrate medical terminology standards such as SNOMED CT or ICD-10.
- Export consultation summaries as PDF.
- Build a web interface using Streamlit or Flask.
- Add confidence scores for extracted clinical entities.

## Author
Vardhaman Patankar