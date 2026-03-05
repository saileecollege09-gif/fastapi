from fastapi import FastAPI
import json




app = FastAPI()


@app.get("/")
def hello():
    return { 'Hello': 'World'}



def load_patients():
    with open("patients.json", "r") as file:
        return json.load(file)


@app.get("/patients/{patient_id}")
def get_patient(patient_id: str):
    patients = load_patients()
    if patient_id in patients:
        return patients[patient_id]
    return {"error": "Patient not found"}
