from typing import List, Literal

from pydantic import BaseModel


class Symptom(BaseModel):
    name: str
    duration: str
    source: Literal["explicit", "inferred"]


class Medication(BaseModel):
    name: str
    dosage: str
    frequency: str
    duration: str
    source: Literal["explicit", "inferred"]


class Investigation(BaseModel):
    name: str
    source: Literal["explicit", "inferred"]


class Diagnosis(BaseModel):
    value: str
    source: Literal["explicit", "inferred"]


class ClinicalData(BaseModel):
    chief_complaint: str

    symptoms: List[Symptom]

    past_medical_history: List[str]

    medications: List[Medication]

    allergies: List[str]

    investigations: List[Investigation]

    diagnosis: Diagnosis

    lifestyle_advice: List[str]

    follow_up: str